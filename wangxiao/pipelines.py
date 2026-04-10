import scrapy
from lxml import etree
import os
from itemadapter import ItemAdapter
from scrapy.pipelines.images import ImagesPipeline


class WangxiaoPipeline:

    def process_item(self, item, spider):
        p_list = item.get("p_list")
        p_name = item.get("p_name")
        content=item.get("content")
        text_analysis=item.get("text_analysis")
        path=os.path.join(*p_list)
        if not os.path.exists(path):
            os.makedirs(path)
        full_path=os.path.join(path,f"{p_name}.md")
        with open(full_path,"a",encoding='utf-8') as f:
            f.write(content)
            f.write("\n")
            f.write(text_analysis)
            f.write("\n")
            f.write("------")
            f.write("\n")
        print("一道题处理完成")
        return item

class WangxiaoImagesPipeline(ImagesPipeline):
    def get_media_requests(self, item, info):
        content=item.get("content")
        text_analysis=item.get("text_analysis")
        ct=etree.HTML(content)
        ta=etree.HTML(text_analysis)
        srcs=ta.xpath("//img/@src")
        srcs=srcs.extend(ct.xpath("//img/@src"))
        if srcs:
            for src in srcs:
                yield scrapy.Request(
                    url=src,
                    meta={
                       " p_list":item.get("p_list"),
                        "p_name":item.get("p_name")
                    }
                )

    def file_path(self, request, response=None, info=None):
        p_list = request.meta["p_list"]
        p_name = request.meta["p_name"]
        file_name=request.url.split("/")[-1]
        file_path = os.path.join(*p_list,f"{p_name}_img")
        return os.path.join(file_path, file_name)

    def item_completed(self, results, item, info):
        # [(True,{url:url,path:path}),(),()]
        for status,resp in results:
            if status:
                url=resp.get("url")
                path=resp.get("path")
                my_path=os.path.join(*path.split('/')[-2:])
                item["content"]=item.get("content").replace(url,my_path)
                item["text_analysis"]=item.get("text_analysis").replace(url,my_path)
        return item
