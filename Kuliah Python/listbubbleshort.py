def liter_100km_ke_mil_galon(liter_per_100km):
    return 235.214583 / liter_per_100km

def mil_galon_ke_liter_100km(mpg):
    return 235.214583 / mpg

# Contoh pengujian
print(liter_100km_ke_mil_galon(3.9))     # 60.31143162393162
print(liter_100km_ke_mil_galon(7.5))     # 31.36194444444444
print(liter_100km_ke_mil_galon(10.0))    # 23.52145833333333
print(mil_galon_ke_liter_100km(60.3))    # 3.9007393587617467
print(mil_galon_ke_liter_100km(31.4))    # 7.490910297239916
print(mil_galon_ke_liter_100km(23.5))    # 10.009131205673757













