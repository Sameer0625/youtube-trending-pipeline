import pandas as pd
import psycopg2

# Read the CSV file
df = pd.read_csv("processed/trending.csv")

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="youtube_pipeline",
    user="postgres",
    password="postgres"
)

cursor = conn.cursor()

# Insert data
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO trending_videos
        (video_id, title, channel_title, published_at, view_count, like_count, comment_count)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (video_id) DO NOTHING;
    """, (
        row["video_id"],
        row["title"],
        row["channel"],
        row["published_at"],
        int(row["views"]),
        int(row["likes"]),
        int(row["comments"])
    ))

conn.commit()
cursor.close()
conn.close()

print("✅ Data loaded successfully into PostgreSQL!")