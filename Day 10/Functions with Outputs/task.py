#Method-1
# def format_name(f_name,l_name):
#     f_name=f_name.title()
#     l_name=l_name.title()
#     return f_name,l_name
# f_name,l_name=format_name("Venkat","ramulu")
# print(f_name,l_name)
#method-2
# def format_name(f_name,l_name):
#     print(f_name.title())
#     print(l_name.title())
#
# format_name("venkat","RAMULU")

#method-3
# def format_name(f_name,l_name):
#     formatted_f_name=f_name.title()
#     formatted_l_name=l_name.title()
#     print(f"{formatted_f_name} {formatted_l_name}")
#
# format_name("j venkat","RAMULU GOUD")

#method-4
# def format_name(f_name,l_name):
#     formatted_f_name=f_name.title()
#     formatted_l_name=l_name.title()
#     return f"{formatted_f_name} {formatted_l_name}"
#
# formatted_string=format_name("j venkat","RAMULU GOUD")
# print(formatted_string)
# print(format_name("j venkat","RAMULU GOUD"))

def function_1(text):
    return text+text

def function_2(text):
    return text.title()

output=function_1("hello")
output2=function_2(function_1("hello"))
print(output)
print(output2)