class Person:
    count = 0  #클래스 속성
    
    def __init__(self):
        Person.count += 1
    @classmethod
    def print_count(pls):
        print(f'{cls.count}명 생성됨') #클래스 속성에는 엑세스 가능
        
    @classmethod
    def create(cls):
        p = cls() #메서드 내 해당 클래스 객체 생성 가능. 즉, p = Person()을 의미함
        return p
ryan = Person(); apeach = Person()
Person.print_count(); print(Person.create()); Person.print_count(); 