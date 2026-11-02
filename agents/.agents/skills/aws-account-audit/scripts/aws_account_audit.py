#!/usr/bin/env python3
"""Read-only AWS account audit using AWS CLI v2.

The script intentionally uses explicit AWS CLI read/list commands so it works
without boto3 and mirrors what an operator can rerun by hand.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


DEFAULT_REGION = "us-east-1"


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def run_aws(
    args: list[str],
    profile: str | None,
    region: str | None = None,
    allow_error: bool = True,
) -> tuple[Any | None, str | None]:
    cmd = ["aws", *args]
    if profile:
        cmd.extend(["--profile", profile])
    if region:
        cmd.extend(["--region", region])
    cmd.extend(["--output", "json"])

    try:
        completed = subprocess.run(
            cmd,
            check=False,
            text=True,
            capture_output=True,
            timeout=120,
        )
    except FileNotFoundError:
        raise SystemExit("aws CLI not found. Install AWS CLI v2 before running this script.")
    except subprocess.TimeoutExpired:
        message = f"Timed out: {' '.join(cmd)}"
        if allow_error:
            return None, message
        raise SystemExit(message)

    if completed.returncode != 0:
        message = completed.stderr.strip() or completed.stdout.strip() or f"exit {completed.returncode}"
        if allow_error:
            return None, message
        raise SystemExit(message)

    stdout = completed.stdout.strip()
    if not stdout:
        return {}, None

    try:
        return json.loads(stdout), None
    except json.JSONDecodeError:
        return {"raw": stdout}, None


def name_from_tags(tags: list[dict[str, Any]] | None) -> str | None:
    for tag in tags or []:
        if tag.get("Key") == "Name":
            return tag.get("Value")
    return None


def money(value: str | float | int | None) -> float:
    try:
        return round(float(value or 0), 4)
    except (TypeError, ValueError):
        return 0.0


def date_range(days: int) -> tuple[str, str]:
    today = dt.date.today()
    start = today - dt.timedelta(days=days)
    return start.isoformat(), today.isoformat()


def month_to_date_range() -> tuple[str, str]:
    today = dt.date.today()
    return today.replace(day=1).isoformat(), today.isoformat()


def cost_by_service(profile: str | None, start: str, end: str) -> dict[str, Any]:
    data, error = run_aws(
        [
            "ce",
            "get-cost-and-usage",
            "--time-period",
            f"Start={start},End={end}",
            "--granularity",
            "MONTHLY",
            "--metrics",
            "UnblendedCost",
            "--group-by",
            "Type=DIMENSION,Key=SERVICE",
        ],
        profile=profile,
        region=DEFAULT_REGION,
    )
    if error:
        return {"error": error}

    services: list[dict[str, Any]] = []
    total = 0.0
    for period in data.get("ResultsByTime", []):
        for group in period.get("Groups", []):
            amount = money(group.get("Metrics", {}).get("UnblendedCost", {}).get("Amount"))
            if amount == 0:
                continue
            total += amount
            services.append(
                {
                    "service": (group.get("Keys") or ["Unknown"])[0],
                    "amount": amount,
                    "unit": group.get("Metrics", {}).get("UnblendedCost", {}).get("Unit", "USD"),
                }
            )

    services.sort(key=lambda item: item["amount"], reverse=True)
    return {"start": start, "end_exclusive": end, "total": round(total, 4), "services": services}


def enabled_regions(profile: str | None) -> tuple[list[str], str | None]:
    data, error = run_aws(
        ["ec2", "describe-regions", "--all-regions"],
        profile=profile,
        region=DEFAULT_REGION,
    )
    if error:
        return [], error

    regions = []
    for region in data.get("Regions", []):
        status = region.get("OptInStatus")
        if status in (None, "opt-in-not-required", "opted-in"):
            regions.append(region["RegionName"])
    return sorted(regions), None


def audit_ec2(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["ec2", "describe-instances"], profile=profile, region=region)
    if error:
        return {"error": error}

    instances = []
    for reservation in data.get("Reservations", []):
        for instance in reservation.get("Instances", []):
            instances.append(
                {
                    "id": instance.get("InstanceId"),
                    "name": name_from_tags(instance.get("Tags")),
                    "type": instance.get("InstanceType"),
                    "state": instance.get("State", {}).get("Name"),
                    "launch_time": instance.get("LaunchTime"),
                    "public_ip": instance.get("PublicIpAddress"),
                    "private_ip": instance.get("PrivateIpAddress"),
                    "vpc_id": instance.get("VpcId"),
                    "subnet_id": instance.get("SubnetId"),
                }
            )
    return {"instances": instances}


def audit_volumes(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["ec2", "describe-volumes"], profile=profile, region=region)
    if error:
        return {"error": error}

    volumes = []
    for volume in data.get("Volumes", []):
        attachments = volume.get("Attachments", [])
        volumes.append(
            {
                "id": volume.get("VolumeId"),
                "name": name_from_tags(volume.get("Tags")),
                "state": volume.get("State"),
                "size_gib": volume.get("Size"),
                "type": volume.get("VolumeType"),
                "encrypted": volume.get("Encrypted"),
                "created": volume.get("CreateTime"),
                "attached_to": [item.get("InstanceId") for item in attachments if item.get("InstanceId")],
            }
        )
    return {"volumes": volumes}


def audit_elastic_ips(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["ec2", "describe-addresses"], profile=profile, region=region)
    if error:
        return {"error": error}
    return {"addresses": data.get("Addresses", [])}


def audit_nat_gateways(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["ec2", "describe-nat-gateways"], profile=profile, region=region)
    if error:
        return {"error": error}

    gateways = []
    for gateway in data.get("NatGateways", []):
        gateways.append(
            {
                "id": gateway.get("NatGatewayId"),
                "state": gateway.get("State"),
                "vpc_id": gateway.get("VpcId"),
                "subnet_id": gateway.get("SubnetId"),
                "connectivity_type": gateway.get("ConnectivityType"),
            }
        )
    return {"nat_gateways": gateways}


def audit_elbv2(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["elbv2", "describe-load-balancers"], profile=profile, region=region)
    if error:
        return {"error": error}

    load_balancers = []
    for lb in data.get("LoadBalancers", []):
        load_balancers.append(
            {
                "name": lb.get("LoadBalancerName"),
                "arn": lb.get("LoadBalancerArn"),
                "type": lb.get("Type"),
                "scheme": lb.get("Scheme"),
                "state": lb.get("State", {}).get("Code"),
                "dns": lb.get("DNSName"),
            }
        )
    return {"load_balancers": load_balancers}


def audit_classic_elb(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["elb", "describe-load-balancers"], profile=profile, region=region)
    if error:
        return {"error": error}

    load_balancers = []
    for lb in data.get("LoadBalancerDescriptions", []):
        load_balancers.append(
            {
                "name": lb.get("LoadBalancerName"),
                "dns": lb.get("DNSName"),
                "scheme": lb.get("Scheme"),
                "instance_count": len(lb.get("Instances", [])),
            }
        )
    return {"classic_load_balancers": load_balancers}


def audit_rds(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["rds", "describe-db-instances"], profile=profile, region=region)
    if error:
        return {"error": error}

    instances = []
    for db in data.get("DBInstances", []):
        instances.append(
            {
                "id": db.get("DBInstanceIdentifier"),
                "class": db.get("DBInstanceClass"),
                "engine": db.get("Engine"),
                "status": db.get("DBInstanceStatus"),
                "multi_az": db.get("MultiAZ"),
                "storage_gib": db.get("AllocatedStorage"),
            }
        )
    return {"db_instances": instances}


def audit_lightsail(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["lightsail", "get-instances"], profile=profile, region=region)
    if error:
        return {"error": error}

    instances = []
    for item in data.get("instances", []):
        instances.append(
            {
                "name": item.get("name"),
                "state": item.get("state", {}).get("name"),
                "bundle_id": item.get("bundleId"),
                "blueprint_id": item.get("blueprintId"),
                "public_ip": item.get("publicIpAddress"),
                "created": item.get("createdAt"),
            }
        )
    return {"instances": instances}


def audit_eks(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["eks", "list-clusters"], profile=profile, region=region)
    if error:
        return {"error": error}
    return {"clusters": data.get("clusters", [])}


def audit_ecs(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["ecs", "list-clusters"], profile=profile, region=region)
    if error:
        return {"error": error}
    return {"cluster_arns": data.get("clusterArns", [])}


def audit_lambda(profile: str | None, region: str) -> dict[str, Any]:
    data, error = run_aws(["lambda", "list-functions"], profile=profile, region=region)
    if error:
        return {"error": error}

    functions = []
    for fn in data.get("Functions", []):
        functions.append(
            {
                "name": fn.get("FunctionName"),
                "runtime": fn.get("Runtime"),
                "last_modified": fn.get("LastModified"),
                "memory_mb": fn.get("MemorySize"),
                "timeout_seconds": fn.get("Timeout"),
            }
        )
    return {"functions": functions}


def audit_s3(profile: str | None) -> dict[str, Any]:
    data, error = run_aws(["s3api", "list-buckets"], profile=profile, region=DEFAULT_REGION)
    if error:
        return {"error": error}
    return {"buckets": data.get("Buckets", [])}


def audit_cloudfront(profile: str | None) -> dict[str, Any]:
    data, error = run_aws(["cloudfront", "list-distributions"], profile=profile, region=DEFAULT_REGION)
    if error:
        return {"error": error}
    items = data.get("DistributionList", {}).get("Items", [])
    return {"distributions": items}


def summarize_region(region_data: dict[str, Any]) -> dict[str, int]:
    summary: dict[str, int] = {}
    mappings = {
        "ec2_instances": ("ec2", "instances"),
        "ebs_volumes": ("ebs", "volumes"),
        "elastic_ips": ("elastic_ips", "addresses"),
        "nat_gateways": ("nat_gateways", "nat_gateways"),
        "load_balancers": ("elbv2", "load_balancers"),
        "classic_load_balancers": ("classic_elb", "classic_load_balancers"),
        "rds_instances": ("rds", "db_instances"),
        "lightsail_instances": ("lightsail", "instances"),
        "eks_clusters": ("eks", "clusters"),
        "ecs_clusters": ("ecs", "cluster_arns"),
        "lambda_functions": ("lambda", "functions"),
    }
    for output_key, (section, item_key) in mappings.items():
        value = region_data.get(section, {}).get(item_key, [])
        summary[output_key] = len(value) if isinstance(value, list) else 0
    return summary


def build_report(profile: str | None, days: int, skip_costs: bool) -> dict[str, Any]:
    identity, identity_error = run_aws(["sts", "get-caller-identity"], profile=profile, region=DEFAULT_REGION)
    if identity_error:
        raise SystemExit(f"Unable to confirm AWS identity: {identity_error}")

    regions, region_error = enabled_regions(profile)
    report: dict[str, Any] = {
        "generated_at": utc_now(),
        "profile": profile or "default",
        "identity": identity,
        "costs": {},
        "regions": {},
        "global": {},
        "errors": [],
    }

    if region_error:
        report["errors"].append({"scope": "regions", "error": region_error})
        regions = [DEFAULT_REGION]

    if not skip_costs:
        month_start, month_end = month_to_date_range()
        recent_start, recent_end = date_range(days)
        report["costs"]["month_to_date"] = cost_by_service(profile, month_start, month_end)
        report["costs"][f"last_{days}_days"] = cost_by_service(profile, recent_start, recent_end)

    for region in regions:
        region_data = {
            "ec2": audit_ec2(profile, region),
            "ebs": audit_volumes(profile, region),
            "elastic_ips": audit_elastic_ips(profile, region),
            "nat_gateways": audit_nat_gateways(profile, region),
            "elbv2": audit_elbv2(profile, region),
            "classic_elb": audit_classic_elb(profile, region),
            "rds": audit_rds(profile, region),
            "lightsail": audit_lightsail(profile, region),
            "eks": audit_eks(profile, region),
            "ecs": audit_ecs(profile, region),
            "lambda": audit_lambda(profile, region),
        }
        region_data["summary"] = summarize_region(region_data)
        report["regions"][region] = region_data

    report["global"]["s3"] = audit_s3(profile)
    report["global"]["cloudfront"] = audit_cloudfront(profile)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a read-only AWS cost and resource audit report.")
    parser.add_argument("--profile", help="AWS CLI profile to use. Defaults to AWS CLI default resolution.")
    parser.add_argument("--days", type=int, default=30, help="Lookback window for recent costs.")
    parser.add_argument("--skip-costs", action="store_true", help="Skip Cost Explorer calls.")
    parser.add_argument("--output", default="/tmp/aws-account-audit.json", help="JSON report path.")
    args = parser.parse_args()

    report = build_report(args.profile, args.days, args.skip_costs)
    output = Path(args.output).expanduser()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")

    print(f"Wrote {output}")
    print(f"Account: {report.get('identity', {}).get('Account')}")
    print(f"Regions scanned: {len(report.get('regions', {}))}")
    if report.get("costs"):
        mtd = report["costs"].get("month_to_date", {})
        if "total" in mtd:
            print(f"Month-to-date unblended cost: {mtd['total']} USD")
        elif "error" in mtd:
            print(f"Cost Explorer error: {mtd['error']}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
