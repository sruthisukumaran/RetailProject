import configparser
from logging import config
from pyspark import SparkConf

# from the both configuration file create a python dictionary as key value pair and return the dictionary to the caller function
# loading the application configs in python dictionary
def get_app_config(env):
    config = configparser.ConfigParser()
    config.read("configs/application.conf")
    app_conf = {}
    for (key, val) in config.items(env):
        app_conf[key] = val
    return app_conf

# we will create a spark config object so that we can pass the same to the spark session builder and create a spark session objecct
# loading the pyspark configs and creating a spark conf object
def get_pyspark_config(env):
    config = configparser.ConfigParser()
    config.read("configs/pyspark.conf")
    pyspark_conf = SparkConf() # creatting a spark conf object, not dictionary
    for (key, val) in config.items(env):
        pyspark_conf.set(key, val)
    return pyspark_conf