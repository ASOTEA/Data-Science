"""
font_utils.py
------------
Matplotlib 한글 폰트 깨짐 문제를 해결하기 위한 유틸 함수 모음
"""

import matplotlib.font_manager as fm
import platform
import os
import matplotlib.pyplot as plt
import numpy as np

def setup_korean_font(verbose=True):
    """
    운영체제별 한글 폰트 설정
    """
    if verbose:
        print("🔍 현재 시스템:", platform.system())
        print("🔍 사용 가능한 폰트 확인 중...")

    korean_fonts = {
        'Windows': ['Malgun Gothic', 'Microsoft YaHei', 'SimHei', 'NanumGothic', 'NanumBarunGothic'],
        'Darwin':  ['AppleGothic', 'Apple SD Gothic Neo', 'NanumGothic', 'NanumBarunGothic'],
        'Linux':   ['DejaVu Sans','NanumBarunGothic', 'NanumGothic', 'UnDotum']
    }

    available_fonts = [f.name for f in fm.fontManager.ttflist]
    system = platform.system()
    fonts_to_try = korean_fonts.get(system, korean_fonts['Linux'])

    found_font = None
    for font in fonts_to_try:
        if font in available_fonts:
            found_font = font
            break

    if found_font:
        plt.rcParams['font.family'] = found_font
        plt.rcParams['axes.unicode_minus'] = False
        if verbose:
            print(f"✅ 한글 폰트 설정 완료: {found_font}")
        return True
    else:
        if verbose:
            print("❌ 적절한 한글 폰트를 찾을 수 없습니다.")
            print("📋 설치된 폰트 중 일부:")
            print([f for f in available_fonts if any(keyword in f.lower() for keyword in ['gothic', 'nanum', 'malgun'])][:10])
        return False


def test_korean_display():
    """
    한글 출력 테스트 (간단한 bar chart)
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    x = ['월', '화', '수', '목', '금', '토', '일']
    y = np.random.rand(7)

    ax.bar(x, y)
    ax.set_title('한글 폰트 테스트')
    ax.set_xlabel('요일')
    ax.set_ylabel('값')

    plt.tight_layout()
    plt.show()


def clear_matplotlib_cache():
    """
    matplotlib 폰트 캐시 초기화
    """
    import matplotlib
    cache_dir = matplotlib.get_cachedir()
    print(f"캐시 디렉토리: {cache_dir}")

    removed = []
    for file in os.listdir(cache_dir):
        if file.endswith('.cache'):
            os.remove(os.path.join(cache_dir, file))
            removed.append(file)

    print(f"✅ 폰트 캐시 초기화 완료 ({len(removed)}개 파일 삭제됨)")
    print("🔄 Python 재시작 후 다시 시도해주세요")
