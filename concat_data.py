import pandas as pd

file_template = 'https://raw.githubusercontent.com/mikey-fernandez2/MTF_addiction_project/refs/heads/main/'
df_vars = pd.read_csv(f'{file_template}variable_names.csv')
questions = pd.read_csv(f'{file_template}questions.csv')
df_8_10 = pd.read_csv(f'{file_template}8_10.csv')
df_12 = pd.read_csv(f'{file_template}12.csv')

# Drop missing mappings to prevent NaN key collisions
df_vars = df_vars.dropna(subset=['Survey Item', '8th/10th Var (col in Sheet 1)', '12th Grade Var (col in Sheet 2)'])

# Generate independent mapping dictionaries to prevent dropping cohort-specific variables
map_8_10 = df_vars.dropna(subset=['8th/10th Var (col in Sheet 1)']).set_index('8th/10th Var (col in Sheet 1)')['IRN'].to_dict()
map_12 = df_vars.dropna(subset=['12th Grade Var (col in Sheet 2)']).set_index('12th Grade Var (col in Sheet 2)')['IRN'].to_dict()

# Apply renaming mappings
df_8_10_mapped = df_8_10.rename(columns=map_8_10)
df_12_mapped = df_12.rename(columns=map_12)

# Standardize structural variables
df_8_10_mapped = df_8_10_mapped.rename(columns={'V501': 'Grade'})
df_12_mapped['Grade'] = 12

# Standardize respondent IDs
df_8_10_mapped['Student_ID'] = df_8_10_mapped['AI_08'].fillna(df_8_10_mapped['AI_10'])
df_12_mapped = df_12_mapped.rename(columns={'RESPONDENT_ID': 'Student_ID'})

# Concatenate utilizing an outer join to retain all variables across cohorts
df_combined = pd.concat([df_8_10_mapped, df_12_mapped], join='outer', ignore_index=True)
df_combined.drop(columns=['AI_08', 'AI_10'], inplace=True)

cols = list(df_combined.columns)
cols = [cols[0]] + [cols[-1]] + cols[1:-1]
df_combined = df_combined[cols]

print(df_combined.head())
df_combined.to_csv('temp.csv', index=False)
