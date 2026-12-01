# src.html → index.html : __LOGO__ 자리에 5E 로고(5E 저장소 js/loading/logo5e.js와 같은 윤곽선)를 넣는다.
import pathlib
d = pathlib.Path(__file__).resolve().parent
p = (d / 'logo5e-path.txt').read_text(encoding='utf-8').strip()
svg = f'<svg class="logo5e" viewBox="11.8 20.9 163.2 104.7" aria-hidden="true"><path d="{p}"/></svg>'
h = (d / 'src.html').read_text(encoding='utf-8').replace('__LOGO__', svg)
(d / 'index.html').write_text(h, encoding='utf-8')
print('index.html', len(h) // 1024, 'KB')
