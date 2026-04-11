# Scrapy settings for wangxiao project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "wangxiao"

SPIDER_MODULES = ["wangxiao.spiders"]
NEWSPIDER_MODULE = "wangxiao.spiders"


# Crawl responsibly by identifying yourself (and your website) on the user-agent
#USER_AGENT = "wangxiao (+http://www.yourdomain.com)"

# Obey robots.txt rules
ROBOTSTXT_OBEY = False
LOG_LEVEL = "WARNING"
# Configure maximum concurrent requests performed by Scrapy (default: 16)
#CONCURRENT_REQUESTS = 32

# Configure a delay for requests for the same website (default: 0)
# See https://docs.scrapy.org/en/latest/topics/settings.html#download-delay
# See also autothrottle settings and docs
#DOWNLOAD_DELAY = 3
# The download delay setting will honor only one of:
#CONCURRENT_REQUESTS_PER_DOMAIN = 16
#CONCURRENT_REQUESTS_PER_IP = 16

# Disable cookies (enabled by default)
#COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:
# DEFAULT_REQUEST_HEADERS = {
#    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#    "Accept-Language": "en",
#    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0",
#    "Cookie": "mantis6894=b257efa65be14991873b1d0df18c1d9f@6894; Hm_lvt_fd91d2ffbfa83c234c1cee672a69326c=1775385416; pc_325465653_exam=fangchan; agentmembers=notSet; sign=jz1; acw_tc=7544591817755330261793319eeee34bfaa3c078b0679843b5512e2ca8; wxLoginUrl=https%3A%2F%2Fks.wangxiao.cn%2Fexampoint%2Flist%3Fsign%3Djz1; userInfo=%7B%22userName%22%3A%22pc_325465653%22%2C%22token%22%3A%227aa0d6b4-7d90-44c1-ba92-4b69a6752dd0%22%2C%22newPlatFormToken%22%3A%22eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJsb2dpblR5cGUiOiJsb2dpbiIsImxvZ2luSWQiOiI5MjE5Yjg5ZTVlNWNlZTJlMDdkNGRmNjAwNzRkZmNkNCIsInJuU3RyIjoiSDVoNUNTeTV1a1FhNjRhUmRrQ2N3VTRMSExrMnhOTzUiLCJ0ZW1wIjpmYWxzZSwiY2hhbm5lbERldmljZSI6ImFwcF9tb2JpbGVAbnVsbCIsIm1vYmlsZSI6IjE4NjU2Mzg3NjkwIn0.Q5W6hvKkczbePMX-6ITIFJ0BCVkyzHHDzc2fzsqs2OY%22%2C%22headImg%22%3Anull%2C%22nickName%22%3A%22186****7690%22%2C%22sign%22%3A%22fangchan%22%2C%22isBindingMobile%22%3A%221%22%2C%22isSubPa%22%3A%220%22%2C%22userNameCookies%22%3A%22Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D%22%2C%22passwordCookies%22%3A%22Zjaf4MyWoxw%3D%22%7D; token=7aa0d6b4-7d90-44c1-ba92-4b69a6752dd0; NewPlatFormToken=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJsb2dpblR5cGUiOiJsb2dpbiIsImxvZ2luSWQiOiI5MjE5Yjg5ZTVlNWNlZTJlMDdkNGRmNjAwNzRkZmNkNCIsInJuU3RyIjoiSDVoNUNTeTV1a1FhNjRhUmRrQ2N3VTRMSExrMnhOTzUiLCJ0ZW1wIjpmYWxzZSwiY2hhbm5lbERldmljZSI6ImFwcF9tb2JpbGVAbnVsbCIsIm1vYmlsZSI6IjE4NjU2Mzg3NjkwIn0.Q5W6hvKkczbePMX-6ITIFJ0BCVkyzHHDzc2fzsqs2OY; UserCookieName=pc_325465653; OldUsername2=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldUsername=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldPassword=Zjaf4MyWoxw%3D; UserCookieName_=pc_325465653; OldUsername2_=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldUsername_=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldPassword_=Zjaf4MyWoxw%3D"
# }

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "wangxiao.middlewares.WangxiaoSpiderMiddleware": 543,
#}

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
DOWNLOADER_MIDDLEWARES = {
    "wangxiao.middlewares.WangxiaoDownloaderMiddleware": 543,
    'wangxiao.middlewares.ProxyDownloaderMiddleware': 100,
}

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
EXTENSIONS = {
   'wangxiao.myextend.MyExtend': 300,
}

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html
ITEM_PIPELINES = {
   # "wangxiao.pipelines.WangxiaoPipeline": 301,
   # "wangxiao.pipelines.WangxiaoImagesPipeline": 300
    "scrapy_redis.pipelines.RedisPipeline": 400,

}
# IMAGES_STORE = "./"
# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# The initial download delay
#AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
#AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
#AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"
#布隆过滤器的配置
DUPEFILTER_CLASS = "scrapy_redis_bloomfilter.dupefilter.RFPDupeFilter"
BLOOMFILTER_BIT = 30
BLOOMFILTER_HASH_NUMBER = 6
BLOOMFILTER_KEY = "xuancheng_bloomfilter"
#redis配置
REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 8
#redis_scrapy相关配置
SCHEDULER="scrapy_redis.scheduler.Scheduler"
SCHEDULER_PERSIST = True
# Set settings whose default value is deprecated to a future-proof value
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"
