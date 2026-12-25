#modules : a file containing code you wand to use in your program ....use import to include a large module(built_in or your own )
#
#print(help("modules")) 
import geometry_utils

result = geometry_utils.pi
result2 = geometry_utils.square(3)
result3 = geometry_utils.cube(3)
result4 = geometry_utils.area(3)
result5 = geometry_utils.cic(3)

print(result)
print(result2)
print(result3)
print(result4)
print(result5)