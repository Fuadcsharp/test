from typing import Annotated
temp:Annotated[float,'celsius']=37.5
Celsius=Annotated[float,"celsius"]
city_temp:Celsius=15.4
print(Celsius.__origin__)
print(Celsius.__metadata__)
print(Celsius.__metadata__[0])