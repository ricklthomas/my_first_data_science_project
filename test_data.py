import sys
import subprocess
subprocess.check_call([sys.executable, "-m", "pip", "install", "seaborn"])
import seaborn as sns
df = sns.load_dataset("iris")
print("sucess! here is the data: ")
print(df.head())
