import sys, re, importlib
sys.path.insert(0,'/home/claude/v3')
import tpl
def build(mod, out):
    importlib.reload(tpl)
    A = importlib.import_module(mod).A
    h = tpl.render(A)
    m=[x for x in re.finditer(r'<style>.*?</style>', h, re.S) if '.hpg{--g:' in x.group(0)]
    assert len(m)==1, f"css blocks: {len(m)}"
    h = h[:m[0].start()] + '<link rel="stylesheet" href="/wp-content/uploads/hpg/hpg.css">' + h[m[0].end():]
    open(out,'w',encoding='utf-8').write(h)
    print(f"{out}  {len(h)} bytes")
    return A
if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
