import pymysql

conn = pymysql.connect(
    host='localhost', user='root', password='207293',
    database='doc_qa', charset='utf8mb4'
)
cur = conn.cursor()

print("=== 最近 5 条记录 ===")
cur.execute("SELECT id, LEFT(question,30), LEFT(answer,50), created_at FROM chat_records ORDER BY id DESC LIMIT 5")
for row in cur.fetchall():
    print(row)

print("\n=== Q25（容器连接）相关记录 ===")
cur.execute("SELECT id, LEFT(answer,100), created_at FROM chat_records WHERE question LIKE '%容器%'")
rows = cur.fetchall()
print(rows if rows else "没有任何记录")

conn.close()
