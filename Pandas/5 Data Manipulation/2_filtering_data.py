
import pandas as pd


##############---------------  Filtering data with single condition  --------------################

#  In this we will filter data based on single condition.




# data = {
#     "name": ["Ali", "Ahmad", "Taha", "Haider", "Ubaid", "Zakria", "Kashif", "Shahzaib"],
#     "age": [20, 22, 34, 19, 16, 28, 35, 17],
#     "salaries": [40000, 50000, 35000, 600000, 58000, 38000, 43000, 80000]
# }


# df = pd.DataFrame(data)

# #  Employees with high salaries
# print("Employees with high_salary")
# high_salary = df[df["salaries"] > 50000]
# print(high_salary)



# #  Employees with low salaries
# print("\nEmployees with low_salary")
# low_salary = df[df["salaries"] < 40000]
# print(low_salary)





# # Employees with age > 20
# print("Older employees")
# older_emp = df[df["age"] > 20]
# print(older_emp)



# # Employees with age < 20
# print("\nYounger employees")
# younger_emp = df[df["age"] < 20]
# print(younger_emp)















##############---------------  Filtering data with Multiple condition  --------------################

#  In this we will filter data based on multiple combined condition.



# data = {
#     "name": ["Ali", "Ahmad", "Taha", "Haider", "Ubaid", "Zakria", "Kashif", "Shahzaib"],
#     "age": [20, 22, 34, 19, 16, 28, 35, 17],
#     "salaries": [40000, 50000, 35000, 60000, 58000, 38000, 43000, 80000]
# }


# df = pd.DataFrame(data) 



# # Employ with (age > 20) &  (salary < 50000)
# print("Older employees with low salaries:")
# j_employ = df[(df["age"] > 20) & (df["salaries"] < 50000)]
# print(j_employ)




# # Employ with (age < 20) &  (salary > 50000)
# print("\n Younger employees with high_salaries")
# s_employ = df[(df["age"] < 20) & (df["salaries"] > 50000)]
# print(s_employ)
