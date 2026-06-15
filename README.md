# Titanic Data Cleaning & Preprocessing

## Problem Statement

Raw datasets often contain missing values, duplicate records, inconsistent data types, and poorly named columns. The goal of this project is to clean and preprocess the Titanic dataset so it becomes suitable for further analysis and machine learning.

## Dataset Information

Dataset: Titanic Dataset

Features include:

* PassengerId
* Survived
* Pclass
* Name
* Sex
* Age
* SibSp
* Parch
* Ticket
* Fare
* Cabin
* Embarked

## Objectives

* Handle missing values
* Remove duplicate records
* Convert data types
* Rename columns
* Create a clean dataset ready for analysis

## Methodology

### Data Loading

The dataset was loaded using Pandas.

### Missing Value Treatment

* Age missing values were replaced using the median.
* Embarked missing values were replaced using the mode.
* Cabin missing values were replaced with "Unknown".

### Duplicate Removal

Duplicate rows were identified and removed.

### Data Type Conversion

Relevant numerical columns were converted into integer format.

### Column Renaming

Several columns were renamed for better readability.

## Results

### Before Cleaning

* Missing values existed in Age, Cabin, and Embarked columns.
* Dataset required preprocessing.

### After Cleaning

* No missing values remained.
* Duplicate records were removed.
* Column names became more descriptive.
* Dataset became analysis-ready.

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Jupyter Notebook

## Output

A cleaned dataset named `cleaned_titanic.csv` was generated and saved for future analysis.

## Conclusion

The Titanic dataset was successfully cleaned and preprocessed. The resulting dataset is suitable for exploratory data analysis and machine learning applications.
