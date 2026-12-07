# SVG smoke, cloud and paint filters

Recipes for making plain SVG shapes look painted or smoky. All are standard SVG 1.1 filter primitives. The browser computes them per pixel at draw time, so the file stays small text and scales to any size, but the result looks raster.

Give every filter a generous region in user units so warped edges are not clipped:

```xml
filterUnits="userSpaceOnUse" x="-60" y="-60" width="W+120" height="H+120" color-interpolation-filters="sRGB"
```

## Cloud: turn a soft shape into smoke

Blur the shape, multiply it by fractal noise, then warp it with the same noise.

```xml
<filter id="cloud" ...>
  <feGaussianBlur in="SourceGraphic" stdDeviation="8" result="b"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.013" numOctaves="4" seed="4" result="n"/>
  <!-- noise red channel -> alpha, with contrast: alpha = gain * R + cut -->
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.4 0 0 0 -0.5" result="na"/>
  <feComposite in="b" in2="na" operator="in" result="c"/>
  <feDisplacementMap in="c" in2="n" scale="16" xChannelSelector="G" yChannelSelector="B"/>
</filter>
```

The two numbers that matter are `gain` and `cut` in the colour matrix:

| Want | gain | cut | Notes |
|---|---|---|---|
| Soft haze that stays mostly whole | 2.3 to 2.6 | -0.4 to -0.6 | Good for mist behind or inside a shape |
| Shape torn into cloud with real holes | 6 to 6.5 | -2.5 to -2.9 | Fractal noise values cluster near 0.5, so low gain never makes holes |
| Fine wisps | 6 | -2.7, with baseFrequency 0.03 and blur 3 | Layer over the body cloud |

Stack two or three clouds at different scales (far haze, body, fine wisps). Keep one crisp, unfiltered element, such as a bright edge or the eyes, so the subject still reads.

Scale `baseFrequency`, `stdDeviation` and displacement `scale` with the drawing: the values above suit a box about 400 units wide.

## Flame edge: lick and curl an outline

Warp at two scales, then add a halo.

```xml
<filter id="lick" ...>
  <feTurbulence type="fractalNoise" baseFrequency="0.009" numOctaves="2" seed="3" result="n1"/>
  <feDisplacementMap in="SourceGraphic" in2="n1" scale="30" xChannelSelector="R" yChannelSelector="G" result="w"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="6" result="n2"/>
  <feDisplacementMap in="w" in2="n2" scale="11" xChannelSelector="G" yChannelSelector="R" result="t"/>
  <feGaussianBlur in="t" stdDeviation="0.7" result="s"/>
  <feGaussianBlur in="t" stdDeviation="12" result="h"/>
  <feComponentTransfer in="h" result="h2"><feFuncA type="linear" slope="0.35"/></feComponentTransfer>
  <feMerge><feMergeNode in="h2"/><feMergeNode in="s"/></feMerge>
</filter>
```

## Dry brush: stop strokes looking machine-clean

```xml
<filter id="brush" ...>
  <feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="9" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feGaussianBlur in="d" stdDeviation="0.25"/>
</filter>
```

Use it on a surface built from hundreds of thin stroked lines that follow the form, coloured by how far each lies from the bright core. One smooth gradient never reads as paint.

## Melt and halo: finish a traced painting

```xml
<filter id="melt" ...><feGaussianBlur stdDeviation="0.6"/></filter>
<filter id="halo" ...>
  <feGaussianBlur in="SourceGraphic" stdDeviation="10" result="h"/>
  <feComponentTransfer in="h" result="h2"><feFuncA type="linear" slope="0.3"/></feComponentTransfer>
  <feMerge><feMergeNode in="h2"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
```

## Pitfalls met in practice

- **Duplicate ids.** A gradient and a filter with the same id silently disables the filter. Prefix ids per drawing.
- **Blown-out white.** Many pale translucent strokes stack to solid white. Weight the palette toward the mid tone and keep highlights few.
- **Visible seams.** If part of a filtered group must also appear in front of something, clip inside the filter (`<g filter><g clip-path>…`), never outside it, or the halo is cut along a straight line.
- **Dark rims.** A cloud placed behind a traced painting shows the painting's darkest outer layer as a border. Raise the tracer's floor or drop the cloud.
- **Self-overlapping ribbons.** A ribbon wider than twice its curl radius folds over itself and punches holes. Widen the curl or thin the ribbon.
- **Renderer differences.** Filters are not GPU-accelerated, some design tools drop them on import, and Safari has had tiling bugs with displacement at certain viewport sizes. Test in the target, and export PNG where filters are not supported, such as app icon pipelines.
