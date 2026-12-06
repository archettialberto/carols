'use strict';
// Faint falling snow behind the lists: three depths (far = small, slow, pale; near = larger, softer,
// faster) for a sense of depth. Never over the content, never in the score, off with reduced motion
// or when the page is hidden.
(() => {
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const canvas = document.createElement('canvas');
  canvas.className = 'snow'; canvas.setAttribute('aria-hidden', 'true');
  document.body.prepend(canvas);
  const ctx = canvas.getContext('2d');
  const layers = [  // size px, fall px/s, alpha, blur px
    {count:34, size:[.8, 1.4], speed:[9, 14], alpha:.10, blur:0},
    {count:20, size:[1.6, 2.4], speed:[16, 24], alpha:.14, blur:0},
    {count:9, size:[2.8, 4], speed:[28, 38], alpha:.16, blur:1.5},
  ];
  let flakes = [], width = 0, height = 0, ink = '#000', boost = 1, last = 0, frame = 0;
  const rand = ([a, b]) => a + Math.random()*(b - a);
  function resize() {
    const ratio = Math.min(devicePixelRatio || 1, 2);
    width = innerWidth; height = innerHeight;
    canvas.width = width*ratio; canvas.height = height*ratio;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    const scale = Math.min(1.4, Math.max(.6, width*height/(1280*800)));  // fewer flakes on phones
    flakes = layers.flatMap(layer => Array.from({length:Math.round(layer.count*scale)}, () => ({
      layer, x:Math.random()*width, y:Math.random()*height, r:rand(layer.size), v:rand(layer.speed),
      sway:Math.random()*Math.PI*2, swaySpeed:rand([.3, .8])})));
    readInk();
  }
  function readInk() {
    ink = getComputedStyle(document.documentElement).getPropertyValue('--ink').trim() || '#000';
    // Pale ink on dark paper reads fainter than dark ink on ivory: twice the opacity there.
    const [r, g, b] = (ink.match(/[0-9a-f]{2}/gi) || []).map(h => parseInt(h, 16));
    boost = r + g + b > 382 ? 2 : 1;
  }
  const active = () => !motion.matches && !document.hidden && document.body.dataset.view !== 'practice';
  function draw(now) {
    frame = requestAnimationFrame(draw);
    const dt = Math.min(.1, (now - (last || now))/1000); last = now;
    ctx.clearRect(0, 0, width, height);
    if (!active()) return;
    ctx.fillStyle = ink;
    for (const layer of layers) {
      ctx.globalAlpha = layer.alpha*boost;
      ctx.filter = layer.blur ? `blur(${layer.blur}px)` : 'none';
      ctx.beginPath();
      for (const f of flakes) {
        if (f.layer !== layer) continue;
        f.y += f.v*dt; f.sway += f.swaySpeed*dt;
        const x = f.x + Math.sin(f.sway)*f.r*4;
        if (f.y - f.r > height) { f.y = -f.r; f.x = Math.random()*width; }
        ctx.moveTo(x + f.r, f.y); ctx.arc(x, f.y, f.r, 0, Math.PI*2);
      }
      ctx.fill();
    }
    ctx.globalAlpha = 1; ctx.filter = 'none';
  }
  addEventListener('resize', resize);
  // The theme changes --ink: follow the appearance button and the device's mode.
  new MutationObserver(readInk).observe(document.documentElement, {attributes:true});
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', readInk);
  resize(); frame = requestAnimationFrame(draw);
})();
