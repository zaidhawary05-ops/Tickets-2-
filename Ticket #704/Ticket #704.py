import logging
logging.basicConfig(level=logging.INFO)

with open("grades.txt","w") as f:
 f.write("zaid")
 logging.info("Saved grades for zaid")