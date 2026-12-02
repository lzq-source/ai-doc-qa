import os
import pymysql

# 连接参数（password 改成你自己的 MySQL 密码）

DB_CONFIG = {
    # os.getenv("DB_HOST","localhost")：先去读取环境变量DB_HOST，如果没有这个变量就用默认值localhost
    "host":os.getenv("DB_HOST","localhost"),  
    "port":3306,
    "user":"root",
    "password": os.getenv("DB_PASSWORD", ""),
    "database":"doc_qa",
    "charset":"utf8mb4",
}

def get_conn():
    """获取一个数据库连接"""
    return pymysql.connect(**DB_CONFIG)

def init_db():
    """程序启动时调用：表不存在就自动建表"""
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                create table if not exists chat_records(
                    id int auto_increment primary key,
                    question text not null,
                    answer text not null,
                    created_at datetime default current_timestamp
                )
            """)
        conn.commit()
    finally:
        conn.close()

def save_record(question,answer):
    """插入一条问答记录"""
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            # 用 %s 占位，参数单独传，不要自己拼字符串
            cur.execute(
                "insert into chat_records(question,answer) values (%s,%s)",
                (question,answer),
            )
            conn.commit()
    finally:
        conn.close()