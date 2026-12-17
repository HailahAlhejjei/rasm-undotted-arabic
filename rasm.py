"""Convert Arabic text to undotted rasm (v2).
Removes diacritics, i'jam dots and seated hamza; keeps standalone hamza (ء).
Letter shapes follow position: medial/initial qaf and noon/yaa share the dotless forms
of fa and beh; final qaf, noon and yaa keep their distinct final shapes."""
import re, sys
DIAC = re.compile('[ً-ٰٟـ]')   # harakat, shadda, sukun, dagger alif, tatweel
BASE = {'ب': 'ٮ', 'ت': 'ٮ', 'ث': 'ٮ', 'ج': 'ح', 'خ': 'ح', 'ذ': 'د', 'ز': 'ر', 'ش': 'س',
        'ض': 'ص', 'ظ': 'ط', 'غ': 'ع', 'ف': 'ڡ', 'ة': 'ه', 'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ؤ': 'و'}
LETTER = re.compile('[ء-يٮٯڡں]')

def undot(text):
    text = DIAC.sub('', text)
    out = []
    for i, ch in enumerate(text):
        nxt = text[i + 1] if i + 1 < len(text) else ''
        final = (not LETTER.match(nxt)) or nxt == 'ء'   # end of word, or before non-joining hamza
        if ch in ('ن', 'ي', 'ئ', 'ى'):
            out.append(('ں' if ch == 'ن' else 'ى') if final else 'ٮ')
        elif ch == 'ق':
            out.append('ٯ' if final else 'ڡ')
        else:
            out.append(BASE.get(ch, ch))
    return ''.join(out)

if __name__ == '__main__':
    print(undot(' '.join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()))
