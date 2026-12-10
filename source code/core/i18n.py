"""
core/i18n.py
다국어 지원을 위한 최소한의 문자열 리소스 시스템.

사용법:
    from core.i18n import t
    ttk.Button(parent, text=t("common.btn_add"))
    messagebox.showinfo(t("common.title_done"), t("item_tab.msg_batch_done", count=3, value=99))

리소스: core/locales/<lang>.py 의 STRINGS 딕셔너리 (ko/en/ja). 파일이 아니라 파이썬
모듈이라서 PyInstaller가 import 분석만으로 exe에 자동 포함시킵니다 - 예전 .json 방식은
빌드할 때 --add-data를 빠뜨리면 번역이 통째로 사라져 모든 글자가 "actor_tab.title" 같은
키 이름으로 나왔습니다.
새 언어를 추가하려면 core/locales/xx.py를 만들고 core/locales/__init__.py에 등록하세요.
"""
import sys

from core.locales import LOCALES

DEFAULT_LANG = "ko"

_current_lang = DEFAULT_LANG


def set_language(lang):
    """UI에 표시할 언어를 바꿉니다 (ko/en/ja)."""
    global _current_lang
    _current_lang = lang


def get_language():
    return _current_lang


def _load(lang):
    data = LOCALES.get(lang)
    if data is None:
        _warn(f"unknown language '{lang}' (available: {', '.join(LOCALES)})")
        return {}
    return data


def _warn(msg):
    print(f"[i18n] {msg}")
    try:
        from core.logger import log
        log.warning(f"[i18n] {msg}")
    except Exception:
        pass


def t(key, **kwargs):
    """키에 해당하는 문자열을 현재 언어로 반환합니다.
    현재 언어에 없으면 기본 언어(ko), 그래도 없으면 키 문자열 자체를 그대로 반환합니다
    (번역이 통째로 누락돼도 프로그램이 죽지 않고 키가 그대로 보이는 정도로만 동작합니다).
    kwargs를 주면 {name} 형태의 자리표시자를 채워 넣습니다."""
    value = _load(_current_lang).get(key)
    if value is None and _current_lang != DEFAULT_LANG:
        value = _load(DEFAULT_LANG).get(key)
    if value is None:
        value = key
    if kwargs:
        try:
            return value.format(**kwargs)
        except Exception:
            return value
    return value


def t_field(namespace, field_key, attr, fallback):
    """옵션 정의(system_limits/스킬·아이템 필드)의 이름/설명처럼, 지금은 JSON/스키마에
    직접 한국어 텍스트가 저장되어 있는 값을 위한 조회 함수입니다.
    '{namespace}.{field_key}.{attr}' 키의 번역이 리소스 파일에 있으면 그것을 쓰고,
    없으면 지금까지 해오던 대로 스키마/설정에 저장된 실제 값(fallback)을 그대로 씁니다.
    나중에 옵션 이름/설명까지 다국어로 옮기고 싶을 때, 코드를 고칠 필요 없이
    리소스 파일에 이 키들만 채워 넣으면 자동으로 우선 적용됩니다."""
    key = f"{namespace}.{field_key}.{attr}"
    value = _load(_current_lang).get(key)
    if value is None and _current_lang != DEFAULT_LANG:
        value = _load(DEFAULT_LANG).get(key)
    return value if value is not None else fallback
