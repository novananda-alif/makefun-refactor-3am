line = "refactor: moved the haunted code into a new folder so future me can be haunted more neatly"
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)

