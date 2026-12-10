"""core/locales - 언어별 문자열 리소스 모음.

각 언어는 {키: 문자열} 딕셔너리 STRINGS를 가진 .py 모듈입니다. 아래처럼 **정적으로** import
해야 PyInstaller가 자동으로 exe에 포함시킵니다 (importlib로 이름을 조합해 동적 import하면
분석에서 빠져 exe에서 번역이 통째로 사라집니다).

새 언어를 추가하려면: xx.py를 만들어 STRINGS를 채우고, 아래 import와 LOCALES에 한 줄씩 추가하세요.
"""
from core.locales import ko, en, ja

LOCALES = {
    "ko": ko.STRINGS,
    "en": en.STRINGS,
    "ja": ja.STRINGS,
}
