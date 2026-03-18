r = 0.1
'''def get_pv(n):
    # 사용자님이 구한 수식을 여기에 대입 (예시)
    maint_pv = sum([(2000 + 1000*(k-1)) / (1+r)**k for k in range(1, n+1)])
    return 10000 + maint_pv'''

def get_pv(n):
    # 사용자님의 멱급수 공식을 파이썬 문법으로 변환
    # 1.1^n은 파이썬에서 1.1**n으로 표기합니다.
    term = 11000* (12/1.1 - 10/(1.1**n) - (n+1)/(1.1**(n+1))) # 예시 구조
    return 10000 + term

def get_eac(n):
    pv_n = get_pv(n)
    pvifa = (1 - (1+r)**-n) / r
    return pv_n / pvifa

for n in range(1, 10):
    print(f"{n}년 주기 EAC: {get_eac(n):.2f}")

'이러한 코드를 통해 EAC,즉 PV를 일정한 기간에 동일하게 나누어 상환한다고 했을때의 금액을 구하는 방법을 알수 있다. 이 내용에서 평가된 EAC를 정수 n에 대해 비교하는 코드를 통해 즉각적인 최적화된 n을 구할수 있다'
