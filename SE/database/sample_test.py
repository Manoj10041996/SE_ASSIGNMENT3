import sqlite3
#import os
#print("Current Working Directory:", os.getcwd())


# Fixed database path
conn = sqlite3.connect("rental_hub_sprint1.db")   # if running from /database folder
cur = conn.cursor()

# ----- USER TABLE -----
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Alice Johnson','alice@example.com','alice123','owner')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Bob Smith','bob@example.com','bob456','renter')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Charlie Davis','charlie@example.com','charlie789','owner')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Diana Brown','diana@example.com','diana555','renter')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Ethan Williams','ethan@example.com','ethan999','renter')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Fiona Lopez','fiona@example.com','fiona111','owner')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('George Miller','george@example.com','george222','renter')")
cur.execute("INSERT INTO user_file (name,email,password,role) VALUES ('Hannah Clark','hannah@example.com','hannah333','owner')")

# ----- ITEM TABLE -----
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (1,'Canon DSLR Camera','Electronics',25.00,'HD camera for photography')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (3,'Mountain Bike','Sports',15.00,'All-terrain mountain bike')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (6,'Laptop (HP)','Electronics',20.00,'Core i5 HP Laptop')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (8,'Drone Camera','Electronics',30.00,'High-resolution drone')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (3,'Camping Tent','Outdoor',12.00,'4-person lightweight tent')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (1,'Projector','Electronics',18.00,'1080p LED Projector')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (6,'Electric Guitar','Music',16.00,'6-string electric guitar')")
cur.execute("INSERT INTO item_file (owner_id,title,category,price_per_day,description) VALUES (8,'GoPro Hero 9','Electronics',22.00,'Action camera with stabilizer')")

# ----- RENTAL TABLE -----
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (1,2,'2025-10-01','2025-10-05','Paid')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (2,4,'2025-10-03','2025-10-07','Active')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (3,5,'2025-10-02','2025-10-08','Paid')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (4,7,'2025-10-09','2025-10-14','Active')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (5,2,'2025-10-11','2025-10-13','Paid')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (6,4,'2025-10-04','2025-10-09','Active')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (7,5,'2025-10-05','2025-10-10','Paid')")
cur.execute("INSERT INTO rental_file (item_id,renter_id,start_date,end_date,status) VALUES (8,7,'2025-10-08','2025-10-12','Active')")

# ----- PAYMENT TABLE -----
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (1,125.00,'Credit Card','Paid in full')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (3,140.00,'PayPal','Paid in full')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (5,24.00,'Cash','Completed')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (7,80.00,'Debit Card','Paid in full')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (2,75.00,'Credit Card','Pending')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (4,120.00,'PayPal','Processing')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (6,90.00,'Cash','Paid')")
cur.execute("INSERT INTO payment_file (rental_id,amount,method,remarks) VALUES (8,110.00,'Debit Card','Pending')")

# ----- FEEDBACK TABLE -----
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (1,2,5,'Excellent camera quality')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (3,5,4,'Laptop works smoothly')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (2,4,5,'Bike in great condition')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (6,4,4,'Projector brightness good')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (5,2,5,'Perfect for camping trip')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (7,5,4,'Guitar sounds nice')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (8,7,5,'Loved the GoPro footage')")
cur.execute("INSERT INTO feedback_file (item_id,renter_id,rating,comments) VALUES (4,7,4,'Drone stable and easy to fly')")

conn.commit()
conn.close()

print("Sample Test Data inserted successfully into all 5 tables!")


