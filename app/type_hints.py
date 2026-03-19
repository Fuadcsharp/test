from typing import Any
table_5:tuple[Any,...]
number:int=12
table_5=(5,12,13)
class City:
    def __init__(self,name,location):
        self.name=name
        self.location=location
Baku=City("Baku",345723955723957238952389)
ct:tuple[City,str]=(Baku,"35C")
for i in ct:
    if isinstance(i,City):
        print(i.name,end=", ")
        print(i.location,end=", ")
        continue
    print(i,end=", ")
