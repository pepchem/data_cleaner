import pandas as pd

file_name = 'students_data.csv'
data = pd.read_csv(file_name)
info = data.info()
duplicate = data.duplicated()
drop_duplicate = data.drop_duplicates()
is_null = drop_duplicate.isnull()
sum_is_null = drop_duplicate.isnull().sum()
names = drop_duplicate['name']
print(names)
lowe_names = names.str.lower()
title_names = names.str.lower().str.title()
drop_duplicate.loc[:, 'name'] = drop_duplicate['name'].str.title()
ages = drop_duplicate['age']
unique_age = ages.unique()
mean_ages = ages.mean(0)
round_mean = mean_ages.__round__()
fill_nan = ages.fillna(round_mean)
drop_duplicate.loc[:, 'age'] = drop_duplicate['age'].fillna(fill_nan)
genders = drop_duplicate['gender']
unique_gender = genders.unique()
drop_duplicate.loc[:, 'gender'] = drop_duplicate['gender'].str.lower().str.title()
grades = drop_duplicate['grade']
replace_grades = grades.replace({'10th':'10','11th':'11'})
drop_duplicate.loc['grade'] = drop_duplicate['grade'].replace({'10th':'10', '11th':'11'})
math_scores = drop_duplicate['math_score']
mean_math_score = math_scores.mean()
fill_math_scores = math_scores.fillna(mean_math_score)
drop_duplicate.loc[:, 'math_score'] = drop_duplicate['math_score'].fillna(mean_math_score)
english_score = drop_duplicate['english_score']
dates = drop_duplicate['enrolled_date']
unique_dates = dates.unique()

dict_date = {
    '10-06-2022':'2022-06-10',
    '06/12/2022':'2022-06-12',
    '2022/06/11':'2022-06-11'
}
replace_dates = dates.replace(dict_date)
drop_duplicate.loc[:, 'enrolled_date'] = drop_duplicate['enrolled_date'].replace(dict_date)

drop_duplicate.to_csv('giuseppe.csv', index=False)


print(duplicate)