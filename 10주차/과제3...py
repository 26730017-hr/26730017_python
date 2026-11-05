s= 'Monty Python'
#슬라이싱 [start:end:step]
#python
print(s[6:12])
print(s[6:])


#monty
print(s[0:5])
print(s[:5])
print(s[5]) #xxx

print(s[::1])

#거꾸로 출력
print(s[::-1])

#문자 자료형 + 문자 자료형(연결)
print(s[:5] + s[6:])

#in문자열안에 문자 혹은 문자열을 포함하고 있는지 체크
#영어는 대소문자를 구분핟다.
print("a" in "Abc") #false
print("a" in "abc") #true
print("a" not in "Abc") #true

#숫자-> 문자로 형변환 str()
name = "홍길동"
age = 21
print("제 이름은"+ name + "입니다")
print("제 나이는"+ str(age)+ "입니다")      

#print % 서식문자 (%d 정수, %f 실수, %c 문자, %s 문자열)
print("제 이름은 %s 입니다" %name)
print("제 이름은 %s 입니다. 저는 %s살 입니다."%(name,age))

#f-string활용해서 문자열 출력
print("제 이름은{name}입니다, 저는 {age}살 입니다.")

#format()활용해서 문자열 출력
print("제 이름은{}입니다, 저는 {}살 입니다.".format(name,age))

#format()번호로 출력 정의(생략하면 순서대로)
print("제 이름은{}입니다, 저는 {}살 입니다.".format(name,age))
