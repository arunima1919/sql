# SQL
#=====
# Structure Query Language
# used to communicate with database using create, read, update, delete

# Data
#=====
# Data is a collection of raw facts and figures
# eg:
"""
Id      Name    place
01      Arun    kochi
02      Arun R  Tvm
03      Rahuk   kochi
"""
# Processing the data and organizing it to make it an information


# data 2 types - Structured and unstructured
# Structured - int, float, urls, characters
# unstructured - image, video, audio

# Database
#=========
# Database is the organized collection of related data
# so it can be easily accessible etc.

# Database Engines
#=================
# Mysql, oracle, potgresql, mongodb
# using python we will connect mysql

# DBMS
#=====
# DBMS is a software that allows users to create, retrieve, update,
# and manage the data in the database
# User -----communicate(SQL)-----DBMS---------Database(mysql server)

# create
# insert
# update
# delete

# create database <databasename>;

# create table tablename( 
#       column_name, datatype, constraints(not necessary),
#               )

# if the constraints is auto_increment, that columnname must be primary key

# describe tablename;

# describe can be seen in sql, panadas, numpy as well
"""
create table employee( id int auto_increment primary key,
		f_name varchar(30) not null,
        l_name varchar(30),
        age int check(age >=18),
        email varchar(50) unique,
        gender enum("female","male","others"),
        status enum("active","inactive") default "active");

insert into employee(f_name,l_name,age,email,gender) values ("arun","s",24,"a@gmail.com","male"),
																	("amal","k",25,"am@gmail.com","male");
"""
# in this case is not possible to add the columnname status and give only to amal. 
# because if you mention 6 columnnames then you have to insert value for those 6 columns values as well. 
# otherwise it will be the error.

# modify table
#=========================================
# keyword --> alter table
# add column
# rename column
# drop column
# modify <columnname> <datatype>;

# alter table name itself :
#           alter table <tablename> rename to <newtablename>;

# modify values inside table
#============================================
# keyword --> update
# set <columnname> = <value> where <condition>;
# for multiple columns
# update <tablename> set column1_name = value, column2_name = value where id = 2;
# to delete a specific value in the table :
#               update <tablename> set <columnname> = null where <condition>

# select * from department,student;
# CROSS JOIN
# This produces a CROSS JOIN (Cartesian product).
"""
 It combines every department with every student.

Since there are:

3 departments
2 students

You get:

3 × 2 = 6 rows

"""
"""
# delete a record
#==================
# keyword --> delete from
# delete from <tablename> where <condition>;

# to delete all data inside table :
#               delete from employee;

# delete from is a kind of looping. if you have a large no of records, use truncate
# keyword to clear all values in the table.

# truncate table employee;

# filter all record of employees who are aged above 25
# select * from employees where age > 25;

# get first name and age of employees who are aged below 25
# get all data of the employees whose first name is arun ("=")
# get all data of the employees having slaary above 20k or above (">=")

# like giving = in where condition != also exist. ( <> same as != )

# AND OR
# to give more than two condition in where.
# select * from employees where age = 25 and gender = 'female';

# between
# select * from employees where age between 26 and 30;

# order by
# is used to sort the result set of a query in either ascending or descending order

# ASC, DESC

# LIMIT
# SQL LIMIT clause is used to restrict the number of records returned by a query.

# AGGREGATE FUNCTIONS
# COUNT()
# SUM()
# AVG()
# MIN()
# MAX()

# SUB QUERY
# select name, mark from academics where mark > (select avg(mark) from academics);

# WHERE NAME LIKE '%A'

# FOREIGN KEY
"""
"""
dept_id         dept-name       hod

1
2
3


std_id      std_name        std_age     dept
1                                       1
2                                       1
3                                       1

"""

# FOREIGN KEY MUST BE MENTIONED SEPERATELY AT THE END OF TABLE CREATION. 
# Syntax
# FOREIGN KEY (department_id) references department(dept_id)

# A primary key uniquely identifies each row within a single database table
# Foreign key links data between two tables by referencing the primary key of another table

# Relationships
#==============
# one to many
# one to one
# many to many
# many to one

# if we are giving foreign key as normal it will be one to many relationship. otherwise will mention explicitly
# one to many above means if we take one student, will have only one department. 
# if we take one department , there will be many students.

# JOIN
# An SQL JOIN is a clause used to combine rows from two or more table based on a related column between them

# INNDER JOIN >> Only rows that have matching values in both tables

# LEFT JOIN >> All rows from the left table, plus matched rows from the right table.
#            Unmatched right row return NULL
# RIGHT JOIN >> All rows from the right table, plus matched rows from the left table.
#            Unmatched left rows return NULL
# OUTER JOIN >> all rows and records from both tables.

# select student_name, dept_name from student join department on student.department_id = department.dept_id;
# just giving join means inner join.. you can give inner join also instead of join.




# from another application if you want to import a data to another application, we use json



# mysql-connector-python
# open console/terminal >> pip install mysql-connector-python

import mysql.connector

connector = mysql.connector.connect(
	host="localhost",  # Server IP or host name
	user="root",    # Your MySQL username
	password="maluk",   # Your MySQL password
	database="company2_db" # The specific database to use
)

if connector.is_connected():
	print("database connected")

cursor = connector.cursor()
cursor.execute("select * from employee")
rows = cursor.fetchall()
for i in rows:
	print(i)

cursor.execute("select country, count(*) from employee group by country")
rows = cursor.fetchall()
for i in rows:
	print(i)

cursor.close()
connector.close()