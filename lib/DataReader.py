from lib import configReader

#defining customers schema
def get_customers_schema():
    schema = "customer_id int,customer_fname string,customer_lname string,username string,password string,address string,city string,state string,pincode string"
    return schema

# creating customers dataframe
def read_customers(spark,env):
    conf = configReader.get_app_config(env)
    customers_file_path = conf["customers.file.path"]
    return spark.read \
        .format("csv") \
        .option("header", "true") \
        .schema(get_customers_schema()) \
        .load(customers_file_path)

#defining orders schema
def get_orders_schema():
    schema = "order_id int,order_date string,customer_id int,order_status string"
    return schema
#creating orders dataframe
def read_orders(spark,env):
    conf = configReader.get_app_config(env)
    orders_file_path = conf["orders.file.path"]
    return spark.read \
        .format("csv") \
        .option("header", "true") \
        .schema(get_orders_schema()) \
        .load(orders_file_path)

#defining products schema
def get_products_schema():
    schema = "product_id int,product_name string,product_price double,product_category string"
    return schema

#creating products dataframe
def read_products(spark,env):
    conf = configReader.get_app_config(env)
    products_file_path = conf["products.file.path"]
    return spark.read \
        .format("csv") \
        .option("header", "true") \
        .schema(get_products_schema()) \
        .load(products_file_path)