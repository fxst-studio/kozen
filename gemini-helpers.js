// Paste into the console of the Gemini chat "Ren Character Design"
// https://gemini.google.com/u/1/app/3c09fabeca31d8c1  (Ryan's account /u/1; never open his other chats)
// Chrome auto-downloads from gemini.google.com land in C:\Users\Ali-a\Desktop\Kozen (already allowed).
// Usage: await window.__gen("Create an image. ...", "name.png");  window.__show(i) / window.__hide()
// Indexes (images with naturalWidth>300, top to bottom of the chat, 2026-12-03 06:00Z):
//  0 Kozen at the cup table (wide)  1 POV hands shuffling  2 ball between fingers  3 Kozen + Zenibako
//  4 Mokume lifts Kozen's wrist (BEST Mokume)  5 Kozen shuffling  6 Kozen avatar (BEST Kozen face, coin)
//  7 lineup: Velvetta, Tetsu, Kozen, Mokume, Zenibako (BEST for Velvetta + Tetsu)  8/9 Kozen to camera closed/open
//  10/11 Zenibako open/closed (OLD: double monocle, do not use)  12/13 Kozen caught closed/open  14 banner
//  15 Zenibako shouting, ONE monocle  16 Zenibako gritting, ONE monocle (BEST Zenibako)
window.__seen = new Set([...document.querySelectorAll('img')].map(i => i.src));
window.__send = function (t) {
  const ed = document.querySelector('rich-textarea .ql-editor, div[contenteditable="true"]');
  ed.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, t);
  setTimeout(() => { const b = document.querySelector('button[aria-label*="Send"],button[aria-label*="Envoyer"]'); b && b.click(); }, 600);
  return !!ed;
};
window.__wait = async function () {
  for (let k = 0; k < 25; k++) {
    await new Promise(r => setTimeout(r, 3000));
    const n = [...document.querySelectorAll('img')].filter(i => i.naturalWidth > 300 && !window.__seen.has(i.src));
    if (n.length) { n.forEach(i => window.__seen.add(i.src)); return n.map(i => i.naturalWidth + 'x' + i.naturalHeight).join(','); }
  }
  return 'timeout';
};
window.__dl = async function (im, name) {   // saves the image silently into Desktop\Kozen
  const c = document.createElement('canvas'); c.width = im.naturalWidth; c.height = im.naturalHeight;
  c.getContext('2d').drawImage(im, 0, 0);
  const b = await new Promise(r => c.toBlob(r, 'image/png'));
  const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name; document.body.appendChild(a); a.click();
  return b.size;
};
window.__gen = async function (p, name) {   // send prompt, wait for the new image, download it
  window.__send(p); const r = await window.__wait(); if (r === 'timeout') return r;
  await new Promise(x => setTimeout(x, 1500));
  const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth > 300);
  return name + ' ' + await window.__dl(imgs[imgs.length - 1], name);
};
// Full-screen view of image idx (for a screenshot -> Grok upload). objectFit contain: Grok output then has side bars to crop.
window.__show = function (idx) {
  const imgs = [...document.querySelectorAll('img')].filter(i => i.naturalWidth > 300 && !i.closest('#__ov'));
  let o = document.getElementById('__ov');
  if (!o) { o = document.createElement('div'); o.id = '__ov'; o.style.cssText = 'position:fixed;inset:0;z-index:2147483647;background:#000;'; document.body.appendChild(o); }
  o.replaceChildren(); const im = new Image(); im.src = imgs[idx].src;
  im.style.cssText = 'width:100vw;height:100vh;object-fit:cover;display:block'; o.appendChild(im);
  return [innerWidth, innerHeight];
};
window.__hide = () => { const o = document.getElementById('__ov'); o && o.remove(); };
// Grok: new chat at https://grok.com/ ; screenshot the __show overlay, upload_image onto the composer (~[870,312]),
// type "Make a 6-second HD 720p video from this exact image ..." + Return; when done read video.currentSrc,
// fetch(src,{credentials:'include'}) -> blob -> <a download> (lands in Desktop\Kozen). Output 1344x672.
