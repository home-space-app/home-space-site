// Docs: copy buttons copy the whole code block next to them.
// Copies text: the Clipboard API where allowed (https or localhost), else the older
// execCommand route, which also works on plain http and in embedded browsers.
async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch {}
  const ta = document.createElement('textarea');
  ta.value = text; ta.setAttribute('readonly', '');
  ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
  document.body.append(ta); ta.select();
  let ok = false;
  try { ok = document.execCommand('copy'); } catch {}
  ta.remove();
  return ok;
}
// Neither worked: select the block so the reader can press Ctrl+C / ⌘C.
function selectBlock(el) {
  const r = document.createRange(); r.selectNodeContents(el);
  const s = getSelection(); s.removeAllRanges(); s.addRange(r);
}
document.querySelectorAll('[data-copy-block]').forEach(btn => {
  btn.addEventListener('click', async () => {
    const pre = btn.closest('.terminal').querySelector('pre');
    const text = pre.innerText.replace(/\n$/, '');
    if (await copyText(text)) btn.textContent = 'Copied';
    else { selectBlock(pre); btn.textContent = 'Press Ctrl+C'; }
    setTimeout(() => (btn.textContent = 'Copy'), 1600);
  });
});
const header = document.querySelector('.site-header');
const onScroll = () => header.classList.toggle('scrolled', scrollY > 8);
addEventListener('scroll', onScroll, { passive: true }); onScroll();
