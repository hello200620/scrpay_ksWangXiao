import json
from urllib.parse import urlencode

import scrapy
from scrapy.linkextractors import LinkExtractor

from wangxiao.items import QuestionItem
from scrapy_redis.spiders import RedisSpider

class KaoshiSpider(RedisSpider):
    name = "kaoshi"
    allowed_domains = ["wangxiao.cn"]
    redis_key = "kaoshi:fbs:start_url"
    # start_urls = ["https://ks.wangxiao.cn/"]

    def parse(self, resp, **kwargs):
        le=LinkExtractor(restrict_xpaths='//div[@class="send-title"]/a')
        a_list=le.extract_links(resp)
        for a in a_list:
            first_title=a.text
            first_url=a.url.replace("TestPaper","exampoint")
            yield scrapy.Request(
                url=first_url,
                callback=self.second_parse,
                meta={'first_title':first_title}
            )

    def second_parse(self,resp):
        le=LinkExtractor(restrict_xpaths='//div[@class="filter-item"]/a')
        a_list=le.extract_links(resp)
        for a in a_list:
            second_title=a.text
            second_url=a.url
            yield scrapy.Request(
                url=second_url,
                callback=self.third_parse,
                meta={
                    'first_title':resp.meta['first_title'],
                    'second_title':second_title
                }
            )

    def third_parse(self,resp):
        points=resp.xpath('//ul[@class="section-point-item"]')
        first_title=resp.meta['first_title']
        second_title=resp.meta['second_title']
        for point in points:
            parents=point.xpath('./ancestor-or-self::ul[@class="chapter-item" or @class="section-item"]')
            p_list=[first_title,second_title]
            for p in parents:
                fu_name="".join(p.xpath('./li[1]/text()').extract()).strip().replace(" ","")
                p_list.append(fu_name)
            point_name="".join(point.xpath('./li[1]/text()').extract()).strip().replace(" ","")
            num=point.xpath('./li[2]/text()').extract_first().split("/")[1]
            sign=point.xpath('./li[3]/span/@data_sign').extract_first()
            subsign=point.xpath('./li[3]/span/@data_subsign').extract_first()
            url='https://ks.wangxiao.cn/practice/listQuestions'
            data={
                    "practiceType": "2",
                    "sign": sign,
                    "subsign": subsign,
                    "examPointType": "",
                    "questionType": "",
                    "top": num
                }
            yield scrapy.Request(
                url=url,
                callback=self.point_parse,
                method="POST",
                body=json.dumps(data),
                headers={
                    "Content-Type": "application/json; charset=utf-8",
                    "X-Requested-With": "XMLHttpRequest",
                    "Cookie":"mantis6894=b257efa65be14991873b1d0df18c1d9f@6894; Hm_lvt_fd91d2ffbfa83c234c1cee672a69326c=1775385416; pc_325465653_exam=fangchan; agentmembers=notSet; sign=jz1; userInfo=%7B%22userName%22%3A%22pc_325465653%22%2C%22token%22%3A%22c4c09117-714b-494d-b830-b47b6499cad4%22%2C%22newPlatFormToken%22%3A%22eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJsb2dpblR5cGUiOiJsb2dpbiIsImxvZ2luSWQiOiI5MjE5Yjg5ZTVlNWNlZTJlMDdkNGRmNjAwNzRkZmNkNCIsInJuU3RyIjoiODhEZDJIYng5cnlCZHhnaGp2R0ZPTm5ZcHZEYm8yMlAiLCJ0ZW1wIjpmYWxzZSwiY2hhbm5lbERldmljZSI6ImFwcF9tb2JpbGVAbnVsbCIsIm1vYmlsZSI6IjE4NjU2Mzg3NjkwIn0.45hKHneCUEm2RRLN1lLfZKDSHhzTC2D2IPXyD2VcEds%22%2C%22headImg%22%3Anull%2C%22nickName%22%3A%22186****7690%22%2C%22sign%22%3A%22fangchan%22%2C%22isBindingMobile%22%3A%221%22%2C%22isSubPa%22%3A%220%22%2C%22userNameCookies%22%3A%22Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D%22%2C%22passwordCookies%22%3A%22Zjaf4MyWoxw%3D%22%7D; token=c4c09117-714b-494d-b830-b47b6499cad4; NewPlatFormToken=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJsb2dpblR5cGUiOiJsb2dpbiIsImxvZ2luSWQiOiI5MjE5Yjg5ZTVlNWNlZTJlMDdkNGRmNjAwNzRkZmNkNCIsInJuU3RyIjoiODhEZDJIYng5cnlCZHhnaGp2R0ZPTm5ZcHZEYm8yMlAiLCJ0ZW1wIjpmYWxzZSwiY2hhbm5lbERldmljZSI6ImFwcF9tb2JpbGVAbnVsbCIsIm1vYmlsZSI6IjE4NjU2Mzg3NjkwIn0.45hKHneCUEm2RRLN1lLfZKDSHhzTC2D2IPXyD2VcEds; UserCookieName=pc_325465653; OldUsername2=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldUsername=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldPassword=Zjaf4MyWoxw%3D; UserCookieName_=pc_325465653; OldUsername2_=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldUsername_=Zbw3X9s%2Fab6xjsd8BD75hg%3D%3D; OldPassword_=Zjaf4MyWoxw%3D; acw_tc=74992b9d17755379803224065ec91ec87036b222b423027ced9f6b2830; wxLoginUrl=https%3A%2F%2Fks.wangxiao.cn%2Fexampoint%2Flist%3Fsign%3Djz1"
                },
                meta={
                    "dont_merge_cookies": True,
                    "p_list":p_list,
                    "point_name":point_name
                }
            )


    def point_parse(self,resp):
        p_list=resp.meta["p_list"]
        point_name=resp.meta["point_name"]
        json_data = resp.json()
        data = json_data.get("Data")
        all_questions=[]
        if data:
            for ds in data:
                questions=ds.get("questions")
                if questions:
                    all_questions.extend(questions)
                else:
                    materials=ds.get("materials")
                    for ms in materials:
                        qs=ms.get("questions")
                        all_questions.extend(qs)

        for q in all_questions:
            content=q.get("content")
            text_analysis=q.get("textAnalysis")
            right_options=[]
            ops=q.get("options")
            options=[]
            if ops:
                for op in ops:
                    name=op.get("name")
                    op_content=op.get("content")
                    xuanxiang=f"{name},{op_content}"
                    options.append(xuanxiang)
                    isRight=op.get("isRight")
                    if isRight:
                        right_options.append(name)
            if right_options:
                content+=f"""
                <p>
                    {'<br/>'.join(options)}
                </p>
                """.strip().replace('\n','').replace(' ','')

            text_analysis = (f"""
            <p>
                {','.join(right_options)}
            </p>
            """).replace(" ",'').strip().replace('\n','')+text_analysis
            t=QuestionItem()
            t["content"]=content
            t["text_analysis"]=text_analysis
            t["p_list"]=p_list
            t["p_name"]=point_name
            print("boom!!!")
            yield t

