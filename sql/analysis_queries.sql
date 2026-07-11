--1. Total Videos
SELECT COUNT(*) AS total_videos
FROM trending_videos;

--2. Top 10 Most Viewed Videos
SELECT title, channel_title, view_count
FROM trending_videos
ORDER BY view_count DESC
LIMIT 10;

-- 3. Top 10 Most Liked Videos
SELECT title, channel_title, like_count
FROM trending_videos
ORDER BY like_count DESC
LIMIT 10;

-- 4. Top 10 Most Commented Videos
SELECT title, channel_title, comment_count
FROM trending_videos
ORDER BY comment_count DESC
LIMIT 10;

-- 5. Top Channels by Total Views
SELECT
    channel_title,
    SUM(view_count) AS total_views
FROM trending_videos
GROUP BY channel_title
ORDER BY total_views DESC
LIMIT 10;