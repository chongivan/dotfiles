#!/usr/bin/env bash
# domain-check.sh — Hybrid RDAP + WHOIS domain availability checker
# Usage: ./domain-check.sh <name> [name2 name3 ...]
# Options:
#   -t <tlds>   Comma-separated TLDs (default: com,app,dev,io,co)
#   -h          Show help
#
# Examples:
#   ./domain-check.sh ivanchong
#   ./domain-check.sh ivanchong -t com,io,app,dev,co,me,xyz
#   ./domain-check.sh lecto calmo readr -t com,app,io

set -euo pipefail

# ── Colors ──────────────────────────────────────────────────────────
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[0;33m'
CYAN='\033[0;36m'
DIM='\033[0;90m'
BOLD='\033[1m'
NC='\033[0m'

# ── Defaults ────────────────────────────────────────────────────────
DEFAULT_TLDS="com,app,dev,io,co"

# ── gTLDs with reliable RDAP support (IANA bootstrap) ──────────────
# These are checked via RDAP (fast, HTTP status codes)
# Source: https://data.iana.org/rdap/dns.json
RDAP_TLDS="com net org app dev xyz me info biz name pro mobi asia tel"

# ── Everything else → WHOIS ─────────────────────────────────────────
# ccTLDs and unlisted TLDs fall back to whois command

# ── WHOIS "not found" patterns per registry ─────────────────────────
# Case-insensitive grep patterns that indicate domain is available
WHOIS_AVAIL_PATTERN="No match|NOT FOUND|No Data Found|Domain not found|No entries found|is free|Status: free|Status: AVAILABLE|No Object Found|The queried object does not exist|DOMAIN NOT FOUND|Nothing found"

# ── Functions ───────────────────────────────────────────────────────

usage() {
    echo "Usage: $(basename "$0") <name> [name2 name3 ...] [-t tlds]"
    echo ""
    echo "Options:"
    echo "  -t <tlds>   Comma-separated TLDs (default: $DEFAULT_TLDS)"
    echo "  -h          Show this help"
    echo ""
    echo "Examples:"
    echo "  $(basename "$0") ivanchong"
    echo "  $(basename "$0") ivanchong -t com,io,app,dev,co,me,xyz"
    echo "  $(basename "$0") lecto calmo readr -t com,app,io"
    exit 0
}

is_rdap_tld() {
    local tld="$1"
    for rt in $RDAP_TLDS; do
        if [[ "$rt" == "$tld" ]]; then
            return 0
        fi
    done
    return 1
}

check_rdap() {
    local domain="$1"
    local httpcode
    httpcode=$(curl -s -o /dev/null -w "%{http_code}" -L --connect-timeout 10 --max-time 15 "https://rdap.org/domain/$domain" 2>/dev/null)

    if [[ "$httpcode" == "404" ]]; then
        echo "AVAILABLE"
    elif [[ "$httpcode" == "200" ]]; then
        echo "TAKEN"
    elif [[ "$httpcode" == "429" ]]; then
        echo "RATE_LIMITED"
    else
        echo "UNKNOWN:$httpcode"
    fi
}

check_whois() {
    local domain="$1"
    local result
    result=$(whois "$domain" 2>&1)

    if echo "$result" | grep -qiE "$WHOIS_AVAIL_PATTERN"; then
        echo "AVAILABLE"
    elif echo "$result" | grep -qiE "Domain Name:|Registry Domain ID:|Creation Date:|Registrar:"; then
        echo "TAKEN"
    else
        echo "UNCLEAR"
    fi
}

# ── Parse Arguments ─────────────────────────────────────────────────
NAMES=()
TLDS="$DEFAULT_TLDS"

while [[ $# -gt 0 ]]; do
    case "$1" in
        -t)
            TLDS="$2"
            shift 2
            ;;
        -h|--help)
            usage
            ;;
        *)
            NAMES+=("$1")
            shift
            ;;
    esac
done

if [[ ${#NAMES[@]} -eq 0 ]]; then
    echo -e "${RED}Error: No names provided${NC}"
    usage
fi

# Convert comma-separated TLDs to array
IFS=',' read -ra TLD_ARRAY <<< "$TLDS"

# ── Header ──────────────────────────────────────────────────────────
echo ""
echo -e "${BOLD}🔍 Domain Availability Check${NC}"
echo -e "${DIM}Names: ${NAMES[*]}${NC}"
echo -e "${DIM}TLDs:  .${TLD_ARRAY[*]// / .}${NC}"
echo ""
printf "${BOLD}%-25s  %-12s  %-8s${NC}\n" "DOMAIN" "STATUS" "METHOD"
echo "─────────────────────────────────────────────────"

# ── Counters ────────────────────────────────────────────────────────
avail_count=0
taken_count=0
unclear_count=0

# ── Check each domain ───────────────────────────────────────────────
for name in "${NAMES[@]}"; do
    for tld in "${TLD_ARRAY[@]}"; do
        domain="${name}.${tld}"

        if is_rdap_tld "$tld"; then
            method="RDAP"
            result=$(check_rdap "$domain")
            sleep_time=0.3
        else
            method="WHOIS"
            result=$(check_whois "$domain")
            sleep_time=1
        fi

        case "$result" in
            AVAILABLE)
                printf "${GREEN}%-25s  ✅ Available   %-8s${NC}\n" "$domain" "$method"
                ((avail_count++))
                ;;
            TAKEN)
                printf "${RED}%-25s  ❌ Taken        %-8s${NC}\n" "$domain" "$method"
                ((taken_count++))
                ;;
            RATE_LIMITED)
                printf "${YELLOW}%-25s  ⏳ Rate limited %-8s${NC}\n" "$domain" "$method"
                # Back off and retry once
                sleep 3
                if is_rdap_tld "$tld"; then
                    result=$(check_rdap "$domain")
                else
                    result=$(check_whois "$domain")
                fi
                if [[ "$result" == "AVAILABLE" ]]; then
                    printf "${GREEN}  └─ Retry:  ✅ Available${NC}\n"
                    ((avail_count++))
                elif [[ "$result" == "TAKEN" ]]; then
                    printf "${RED}  └─ Retry:  ❌ Taken${NC}\n"
                    ((taken_count++))
                else
                    printf "${YELLOW}  └─ Retry:  ⚠️  Still unclear${NC}\n"
                    ((unclear_count++))
                fi
                ;;
            UNCLEAR)
                printf "${YELLOW}%-25s  ⚠️  Unclear     %-8s${NC}\n" "$domain" "$method"
                ((unclear_count++))
                ;;
            *)
                printf "${YELLOW}%-25s  ⚠️  %-11s %-8s${NC}\n" "$domain" "$result" "$method"
                ((unclear_count++))
                ;;
        esac

        sleep "$sleep_time"
    done
done

# ── Summary ─────────────────────────────────────────────────────────
echo "─────────────────────────────────────────────────"
echo -e "${BOLD}Summary:${NC} ${GREEN}$avail_count available${NC} · ${RED}$taken_count taken${NC} · ${YELLOW}$unclear_count unclear${NC}"
echo ""

if [[ $unclear_count -gt 0 ]]; then
    echo -e "${DIM}⚠️  Unclear results: verify manually at https://lookup.icann.org${NC}"
fi

if [[ $avail_count -gt 0 ]]; then
    echo -e "${DIM}💡 Tip: Verify top picks at a registrar before purchasing${NC}"
fi
echo ""
