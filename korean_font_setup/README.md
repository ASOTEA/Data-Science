# Korean Font Setup for Matplotlib

- Matplotlib에서 한글 깨짐 문제를 해결하기 위한 간단한 유틸리티입니다.
- korean_font_setup.ipynb 보고 사용하는 것을 추천

### 한글 폰트 설치 방법

```cmd
!sudo apt-get install -y fonts-nanum
!sudo fc-cache -fv
!rm ~/.cache/matplotlib -rf
```


###  참고자료
> 출처1 : https://dacon.io/competitions/official/236575/codeshare/12978

> 출처2: https://teddylee777.github.io/colab/colab-korean/

