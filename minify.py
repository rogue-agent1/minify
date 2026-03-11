#!/usr/bin/env python3
"""minify - Minify JSON/CSS. Zero deps."""
import sys,json,re
def minify_json(text):return json.dumps(json.loads(text),separators=(',',':'))
def minify_css(text):
    text=re.sub(r'/\*.*?\*/','',text,flags=re.DOTALL)
    text=re.sub(r'\s+',' ',text)
    for c in ':{};,':text=text.replace(f' {c}',c).replace(f'{c} ',c)
    return text.strip()
def main():
    if len(sys.argv)<2:print('Usage: minify.py <file> [--type json|css]');sys.exit(1)
    fn=sys.argv[1];text=open(fn).read()
    ft=sys.argv[sys.argv.index('--type')+1] if '--type' in sys.argv else ('json' if fn.endswith('.json') else 'css')
    result=minify_json(text) if ft=='json' else minify_css(text)
    print(result)
    saved=len(text)-len(result)
    sys.stderr.write(f'{saved:,} bytes saved ({saved/len(text)*100:.0f}%)\n')
if __name__=='__main__':main()
