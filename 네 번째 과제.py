#과제 25
keys = input("키를 입력하세요: ").split()
values = list(map(int,input("값을 입력하세요: ").split()))

x = {key: value for key, value in zip(keys,values) if value not in [30, 60]}
print(x)

#과제 26
park = {'korean':94, 'english':91, 'mathematics':89, 'science':83}
print("english 점수: ", park['english']," science 점수: ", park['science'])

#과제 27
kim = {'korean':94, 'english':91, 'mathematics':89, 'science':83}
kim.update(korean=100, english=100, mathematics=100, science=100)
print(kim)

#과제 28
lee = {'korean':94, 'english':91, 'mathematics':89, 'science':83}
print('english' in lee)

del lee['english']
print(lee)

#과제 29
lim = {'korean':94, 'english':91, 'mathematics':89, 'science':83}
for i,j in lim.items():
    print(i,j)

#과제 30
choi = {'korean':94, 'english':91, 'mathematics':89, 'science':83}
x = {key: value for key, value in choi.items() if value >= 90}
print(x.keys())

#과제 31
yoo = {'korean':94, 'english':91, 'mathematics':89, 'science':83}
average = sum(yoo.values()) / len(yoo)
print("평균: ", average)