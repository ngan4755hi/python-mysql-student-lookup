USE student_lookup_demo;
INSERT INTO schools (id,name,address,phone) VALUES (1,'Truong THPT Demo',NULL,NULL);
INSERT INTO school_years (id,name,start_date,end_date,status) VALUES (1,'2026-2027','2026-09-01','2027-05-31','active');
INSERT INTO grades (id,name,code,sort_order) VALUES (1,'Khoi 10','10',1),(2,'Khoi 11','11',2);
INSERT INTO classes (id,class_name,grade_id,is_selected_class,sort_order,status) VALUES (1,'10A1',1,0,1,'active'),(2,'10A2',1,0,2,'active'),(3,'11A1',2,0,1,'active');
INSERT INTO competition_periods (id,school_year_id,name,start_date,end_date,status) VALUES (1,1,'Thang 9 - Demo','2026-09-01','2026-09-30','closed');
INSERT INTO criteria (id,code,name,max_base_score,description,sort_order) VALUES (1,'NE','Ne nep',300.00,'Tieu chi minh hoa',1);
INSERT INTO violation_types (id,criterion_id,code,name,description,category,group_key,point_value,point_type,demote_rank,multiply_for_selected_class,active,sort_order) VALUES
(1,1,'DEMO_LATE','Di hoc muon','Du lieu minh hoa','individual',NULL,2.00,'deduction',0,1,1,1),
(2,1,'DEMO_UNIFORM','Sai dong phuc','Du lieu minh hoa','individual',NULL,1.00,'deduction',0,1,1,2);
INSERT INTO students (id,student_code,full_name,date_of_birth,gender,class_id,phone,status) VALUES
(1,'DEMO1001','Nguyen Van An','2010-03-12','Nam',1,NULL,'active'),
(2,'DEMO1002','Tran Thi Binh','2010-07-21','Nu',1,NULL,'active'),
(3,'DEMO1003','Le Minh Chau','2010-11-05','Nu',2,NULL,'active'),
(4,'DEMO1101','Pham Gia Huy','2009-02-14','Nam',3,NULL,'active');
-- DEMO1001 has no violations; DEMO1002 has three.
INSERT INTO student_violations (id,student_id,class_id,period_id,violation_type_id,violation_date,quantity,base_point,multiplier,deducted_point,demote_rank,note,created_by) VALUES
(1,2,1,1,1,'2026-09-05',1,2.00,1.00,-2.00,0,'Synthetic record 1',NULL),
(2,2,1,1,2,'2026-09-12',1,1.00,1.00,-1.00,0,'Synthetic record 2',NULL),
(3,2,1,1,1,'2026-09-18',2,2.00,1.00,-4.00,0,'Synthetic record 3',NULL);
