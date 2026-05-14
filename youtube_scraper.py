import yt_dlp
from config import setup_logger, ScraperError

logger = setup_logger("youtube_scraper")

def fetch_video_metadata(url: str) -> dict:
    logger.info(f"Scraping metadata for: {url}")
    ydl_opts = {
        "quiet": True,
        "skip_download": True,
        "extract_flat": False,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return {
                "title":       info.get("title", ""),
                "description": info.get("description", ""),
                "tags":        info.get("tags", []),
                "view_count":  info.get("view_count", 0),
                "like_count":  info.get("like_count", 0),
                "duration":    info.get("duration", 0),
                "channel":     info.get("uploader", ""),
                "upload_date": info.get("upload_date", ""),
            }
    except Exception as e:
        logger.error(f"Scrape failed: {e}")
        raise ScraperError(str(e))