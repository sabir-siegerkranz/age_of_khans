// DRAFT, UI-43: the flags, faces and pictures of events become short addresses (blob:) at their first use, so a window does not carry half a megabyte of letters each time it opens.
// Goes in right after the constants FLAGPNG, POR and PICS. The bytes are the same, so the picture is the same.
for (const box of [FLAGPNG, POR, PICS]) for (const k in box) { let u = box[k], done = !/^data:/.test(u);
  Object.defineProperty(box, k, { enumerable: true, configurable: true, get() { if (!done) { done = true; try { const i = u.indexOf(','), b = atob(u.slice(i + 1)), a = new Uint8Array(b.length); for (let n = 0; n < a.length; n++) a[n] = b.charCodeAt(n); u = URL.createObjectURL(new Blob([a], { type: u.slice(5, u.indexOf(';')) })); } catch (e) { } } return u; } }); }
