CREATE TABLE trending_videos (
    video_id VARCHAR(100) PRIMARY KEY,
    title TEXT,
    channel_title TEXT,
    published_at TIMESTAMP,
    view_count BIGINT,
    like_count BIGINT,
    comment_count BIGINT
);