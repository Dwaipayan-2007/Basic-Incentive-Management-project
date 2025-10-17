#Establishing connection

import mysql.connector as bridge
mydb=bridge.connect(host="localhost",user='root',password='dwaipayan_8@2007')
if mydb.is_connected():
    print("Successfully connected to MySQL Database.")

#Creating database and table
    
mycursor=mydb.cursor()
mycursor.execute('create database if not exists INCENTIVES')
mycursor.execute('use INCENTIVES')
mycursor.execute('create table if not exists registrations(Enterprise_name varchar(50), password varchar(15))')

while True:
    print('1. Register\n2. Login\n3. Exit')
    ch=int(input('Select 1 for registration, 2 for logging in or 3 for Exit: '))

#Registration
    
    if ch==1:
        name=input('Name of the company: ')
        pw=input('Password: ')
        mycursor.execute("insert into registrations values('"+name+"','"+pw+"')")
        mydb.commit()
        mycursor.execute("select count(*) from registrations")
        lct=list(mycursor.fetchone())
        ct=lct[0]
        print('Registration completed\nThis is company no.',ct,'to be registered.')

#Login
        
    elif ch==2:
        name=input('Name of the company: ')
        mycursor.execute("select Enterprise_name from registrations where Enterprise_name='"+name+"'")
        ent1=mycursor.fetchone()
        if ent1 is not None:
            pw=input('Password: ')
            mycursor.execute("select password from registrations where password='"+pw+"'")
            a=mycursor.fetchone()
            if a is not None:
                print('Login Succesful')
                print('\t\t\t\t\t\t  =:=:=:= Sales and Incentives =:=:=:=')
                mycursor.execute('create table if not exists incentives(Category varchar(15) primary key,percent_incentive int,Termination int)')
                mycursor.execute('create table if not exists sales(Product varchar(20),Brand varchar(15),Category varchar(15),USP int,Quantity int,Amount float, Incentive float)')
                mycursor.execute('create table if not exists exports(Product varchar(20),Brand varchar(15),percent_export int,Net_export float,percent_incentive int,Incentive float)')

                while True:
                    print("1. Show Tables\n2. Add/update incentives\n3. Add/update sales\n4. Add/update exports\n5. Show incentives\n6. Search Product\n7. Delete entries\n8. Exit")
                    a=int(input('Enter your choice: '))

#Show tables
                    
                    if a==1:
                        def f1(x):
                            for b in mycursor:
                                print(b)
                            else:
                                print('Table empty or no more rows in table',x)
                        u='incentives'
                        print('Table incentives')
                        mycursor.execute('select* from incentives order by category')
                        f1(u)
                        print('All information prompted are mandatory to be filled.')
                        lm=int(input('Enter no. of brands: '))
                        for q in range(lm):
                            br=input('Enter brand: ')
                            print('Table sales')
                            v='sales'
                            mycursor.execute("select* from sales where brand='"+br+"' order by product")
                            f1(v)
                            print('Table exports')
                            z='exports'
                            mycursor.execute("select* from exports where brand='"+br+"' order by product")
                            f1(z)
                        
#Add/update incentives
                            
                    elif a==2:
                        print('All information prompted are mandatory to be filled.')
                        c=int(input('No. of entries: '))
                        for d in range(c):
                            cat1=input('Product category: ')
                            inc1=int(input('Incentive offered(%): '))
                            it=int(input('Termination year: '))
                            mycursor.execute("select* from incentives where Category='"+cat1+"'")
                            row1=mycursor.fetchone()
                            if row1 is not None:
                                mycursor.execute("update incentives set percent_incentive='"+str(inc1)+"',Termination='"+str(it)+"' where Category='"+cat1+"'")
                                mydb.commit()
                            else:
                                mycursor.execute("insert into incentives values('"+cat1+"','"+str(inc1)+"','"+str(it)+"')")
                                mydb.commit()
                        print('Successfully updated')
                    
#Add/update sales
                        
                    elif a==3:
                        print('All information prompted are mandatory to be filled.')
                        e=int(input('No. of entries: '))
                        for f in range(e):
                            pd1=input('Enter product: ')
                            br1=input('Enter brand: ')
                            cat2=input('Product category: ')
                            usp=int(input('Enter USP: '))
                            qty=int(input('Enter quantity: '))
                            amt1=usp*qty
                            mycursor.execute("select percent_incentive from incentives where Category='"+cat2+"'")
                            lst1=list(mycursor.fetchone())
                            val1=lst1[0]
                            inc2=amt1*val1/100
                            mycursor.execute("select* from sales where brand='"+br1+"' and product='"+pd1+"'")
                            row2=mycursor.fetchone()
                            if row2 is not None:
                                mycursor.execute("update sales set usp='"+str(usp)+"',quantity='"+str(qty)+"',amount='"+str(amt1)+"',incentive='"+str(inc2)+"' where brand='"+br1+"' and product='"+pd1+"'")
                                mydb.commit()
                            else:
                                mycursor.execute("insert into sales values('"+pd1+"','"+br1+"','"+cat2+"','"+str(usp)+"','"+str(qty)+"','"+str(amt1)+"','"+str(inc2)+"')")
                                mydb.commit()
                        print('Successfully updated')
                        
#Add/update exports
                        
                    elif a==4:
                        print('All information prompted are mandatory to be filled.')
                        m=int(input('No. of entries: '))
                        for i in range(m):
                            pd2=input('Enter product: ')
                            br2=input('Enter brand: ')
                            exp=int(input('Export %: '))
                            mycursor.execute("select amount from sales where product='"+pd2+"' and brand='"+br2+"'")
                            lst2=list(mycursor.fetchone())
                            val2=lst2[0]
                            amt2=exp*val2/100
                            inc3=int(input('Enter incentive percentage on export: '))
                            inc4=inc3*amt2
                            mycursor.execute("select* from exports where product='"+pd2+"' and brand='"+br2+"'")
                            row3=mycursor.fetchone()
                            if row3 is not None:
                                mycursor.execute("update exports set percent_export='"+str(exp)+"',Net_export='"+str(amt2)+"',percent_incentive='"+str(inc3)+"',incentive='"+str(inc4)+"' where product='"+pd2+"' and brand='"+br2+"'")
                                mydb.commit()
                            else:
                                mycursor.execute("insert into exports values('"+pd2+"','"+br2+"','"+str(exp)+"','"+str(amt2)+"','"+str(inc3)+"','"+str(inc4)+"')")
                                mydb.commit()
                        print('Successfully updated')
                  
#Show incentives
                        
                    elif a==5:
                        n=input('Product name: ')
                        br3=input('Enter brand: ')
                        mycursor.execute("select incentive from sales where product='"+n+"' and brand='"+br3+"'")
                        lst3=list(mycursor.fetchone())
                        inc5=lst3[0]
                        mycursor.execute("select incentive from exports where product='"+n+"' and brand='"+br3+"'")
                        k=mycursor.fetchone()
                        if k is not None:
                            mycursor.execute("select incentive from exports where product='"+n+"' and brand='"+br3+"'")
                            lst4=list(mycursor.fetchone())
                            inc6=lst4[0]
                            total=inc5+inc6
                        else:
                            total=inc5
                        print('Total incentive on sales of',n,'is',total)
                        
#Search product
                        
                    elif a==6:
                        j=input('Product name: ')
                        br4=input('Enter brand: ')
                        mycursor.execute("select* from sales where product='"+j+"' and brand='"+br4+"'")
                        row4=mycursor.fetchone()
                        print(row4)
                        mycursor.execute("select* from exports where product='"+j+"' and brand='"+br4+"'")
                        row5=mycursor.fetchone()
                        if row5 is not None:
                            mycursor.execute("select* from exports where product='"+j+"' and brand='"+br4+"'")
                            row6=mycursor.fetchone()
                            print(row6)

#Delete entries
                            
                    elif a==7:
                        p=input('Product name: ')
                        br5=input('Enter brand: ')
                        mycursor.execute("delete from sales where product='"+p+"' and brand='"+br5+"'")
                        mydb.commit()
                        mycursor.execute("select* from exports where product='"+p+"' and brand='"+br5+"'")
                        row7=mycursor.fetchone()
                        if row7 is not None:
                            mycursor.execute("delete from exports where product='"+p+"' and brand='"+br5+"'")
                            mydb.commit()
                        print('Successfully deleted')

#Exit
                        
                    else:
                        print('Exited')
                        break
#Login else part
                    
            else:
                print('INVALID PASSWORD')
                break
        else:
            print('ACCOUNT NOT FOUND')
            break
    elif ch==3:
        print('Exited')
        break
    else:
        break
#Cleaning up the environment
    
mydb.close()
                        
                            
