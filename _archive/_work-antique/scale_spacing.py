import re,sys
src=open('css/style.scss').read().split('\n')
EXC=re.compile(r'header|nav|\.button|button|input|select|textarea|dropdown|logo|owl-|tripadvisor|TA_|#open|#close|hamburger|menu',re.I)
PROP=re.compile(r'^(\s*)((?:margin|padding)(?:-(?:top|right|bottom|left))?|gap|row-gap|column-gap|top|right|bottom|left|inset)(\s*:\s*)([^;{}]+?)(\s*;)(.*)$')
TOK=re.compile(r'(?<![\w.$#-])(-?\d*\.?\d+)(px|rem)\b')
stack=[]; buf=''; out=[]; changed=0; inblockcomment=False
for line in src:
    code=re.sub(r'/\*.*?\*/','',line)
    # block comment spanning lines
    if inblockcomment:
        if '*/' in line: inblockcomment=False
        out.append(line); continue
    if '/*' in code and '*/' not in code:
        inblockcomment=True; code=code.split('/*')[0]
    # declaration?
    m=PROP.match(line)
    sel_all=' '.join(stack)
    if m and not EXC.search(sel_all) and '{' not in code:
        ind,prop,colon,val,semi,rest=m.groups()
        if not re.search(r'\$|var\(--u\)|vh|cqw|kitchen|vmin|vmax|!important\s*$',val):
            def rep(mo):
                n=float(mo.group(1)); u=mo.group(2)
                px=n*16 if u=='rem' else n
                if abs(px)<=2: return mo.group(0)
                s=('%.2f'%px).rstrip('0').rstrip('.')
                return 'calc(%s * var(--u))'%s
            newval=TOK.sub(rep,val)
            if newval!=val:
                line=ind+prop+colon+newval+semi+rest.rstrip()+' /* SCALED: this gap shrinks with the text size */'
                changed+=1
    out.append(line)
    # update stack with braces (code only)
    c=code
    if '{' in c:
        sel=(buf+' '+c.split('{')[0]).strip(); buf=''
        stack.append(sel)
        # extra closes on same line
        for _ in range(c.count('}')): 
            if stack: stack.pop()
        extra=c.count('{')-1
        for _ in range(extra): stack.append('')
    elif '}' in c:
        for _ in range(c.count('}')):
            if stack: stack.pop()
        buf=''
    elif c.strip().endswith(',') and ':' not in c.split(',')[0][-1:]:
        buf+=' '+c
    elif not c.strip() or c.strip().endswith(';'):
        buf=''
open('css/style.scss','w').write('\n'.join(out))
print('changed lines',changed)
