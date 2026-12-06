class Person:
    count = 0
    def __init__(self):
        self.bag = []
    def put_bag(self,stuff):
self.bag.append(stuff)
    
james = Person()
    
Person.count += 1
james.put_bag('은메달')

maria = Person()
Person.count += 1
maria.put_bag('동메달')

print(james.bag)
print(maria.bag)
print(f'Person 수:{Person.xount}')