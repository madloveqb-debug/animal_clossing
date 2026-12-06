class Person:
    bag = []
    
    def put_bag(self, stuff):
        self.bag.append(stuff)
        
Person.bag = ['금메달']
james = Person()
james.put_bag('은메달')

maria = Person()
maria.put_bag('동메달')

print(james.bag)
print(maria.bag)
#self는 의미적으로는 에매하다.