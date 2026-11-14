# coding: utf-8
from json import loads
from time import sleep, time
import json
from pathlib import Path
from os.path import exists
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities


class Concert(object):
    def __init__(self, session, price, real_name, nick_name, ticket_num, damai_url, target_url):
        self.session = session  # 场次序号优先级
        self.price = price  # 票价序号优先级
        self.real_name = real_name  # 实名者序号
        self.status = 0  # 状态标记
        self.time_start = 0  # 开始时间
        self.time_end = 0  # 结束时间
        self.num = 0  # 尝试次数
        self.ticket_num = ticket_num  # 购买票数
        self.nick_name = nick_name  # 用户昵称
        self.damai_url = damai_url  # 大麦网官网网址
        self.target_url = target_url  # 目标购票网址
        self.driver = None

    def isClassPresent(self, item, name, ret=False):
        try:
            result = item.find_element(By.CLASS_NAME, name)
            if ret:
                return result
            else:
                return True
        except:
            return False

    def get_cookie(self):
        self.driver.get(self.damai_url)
        print(u"###请点击登录###")
        while self.driver.title.find('大麦网-全球演出赛事官方购票平台') != -1:  # 等待网页加载完成
            sleep(1)
        print(u"###请扫码登录###")
        while self.driver.title == '大麦登录':  # 等待扫码完成
            sleep(1)
        Path("cookies.json").write_text(json.dumps(self.driver.get_cookies()), encoding="utf-8")
        print(u"###Cookie保存成功###")

    def set_cookie(self):
        try:
            cookies = json.loads(Path("cookies.json").read_text(encoding="utf-8"))  # 载入cookie
            for cookie in cookies:
                allowed={'name','value','domain','path','secure','httpOnly','expiry','sameSite'}
                cookie_dict={k:v for k,v in cookie.items() if k in allowed}
                self.driver.add_cookie(cookie_dict)
            print(u'###载入Cookie###')
        except Exception as e:
            print(e)

    def login(self):
        print(u'###开始登录###')
        self.driver.get(self.target_url)
        WebDriverWait(self.driver, 10, 0.1).until(EC.title_contains('大麦网'))
        self.set_cookie()

    def enter_concert(self):
        print(u'###打开浏览器，进入大麦网###')
        if not exists('cookies.json'):   # 如果不存在cookie.pkl,就获取一下
            self.driver = webdriver.Chrome()
            self.get_cookie()
            print(u'###成功获取Cookie，重启浏览器###')
            self.driver.quit()

        options = webdriver.ChromeOptions()
        # 禁止图片、js、css加载
        prefs = {"profile.managed_default_content_settings.images": 2,
                 "profile.managed_default_content_settings.javascript": 1,
                 'permissions.default.stylesheet': 2}
        options.add_experimental_option("prefs", prefs)

        # 更换等待策略为不等待浏览器加载完全就进行下一步操作
        capa = DesiredCapabilities.CHROME
        options.page_load_strategy = "normal"

        self.driver = webdriver.Chrome(options=options)
        self.login()
        self.driver.refresh()
        try:
            locator = (By.XPATH, "/html/body/div[1]/div/div[3]/div[1]/a[2]/div")
            WebDriverWait(self.driver, 5, 0.3).until(EC.text_to_be_present_in_element(locator, self.nick_name))
            self.status = 1
            print(u"###登录成功###")
            self.time_start = time()
        except:
            self.status = 0
            self.driver.quit()
            raise Exception(u"***错误：登录失败,请删除cookie后重试***")

    def choose_ticket(self):
        print(u"###进入抢票界面###")
        while self.driver.title.find('确认订单') == -1:  # 如果跳转到了确认界面就算这步成功了，否则继续执行此步
            self.num += 1

            if self.driver.current_url.find("buy.damai.cn") != -1:
                break

            # 确认页面刷新成功
            try:
                #box = self.driver.find_element(By.CLASS_NAME, 'perform__order__box')
                box = WebDriverWait(self.driver, 1, 0.1).until(EC.presence_of_element_located((By.CLASS_NAME, 'perform__order__box')))
            except:
                raise Exception(u"***Error: 页面刷新出错***")

            try:
                buybutton = box.find_element(By.CLASS_NAME, 'buybtn')
                buybutton_text = buybutton.text
            except:
                raise Exception(u"***Error: buybutton 位置找不到***")

            if buybutton_text == "即将开抢" or buybutton_text == "即将开售":
                self.status = 2
                raise Exception(u"---尚未开售，刷新等待---")

            try:
                selects = box.find_elements(By.CLASS_NAME, 'perform__order__select')
                for item in selects:
                    if item.find_element(By.CLASS_NAME, 'select_left').text == '场次':
                        session = item
                        # print('\t场次定位成功')
                    elif item.find_element(By.CLASS_NAME, 'select_left').text == '票档':
                        price = item
                        # print('\t票档定位成功')

                session_list = session.find_elements(By.CLASS_NAME, 'select_right_list_item')
                # print('可选场次数量为：{}'.format(len(session_list)))
                for i in self.session:  # 根据优先级选择一个可行场次
                    j = session_list[i-1]
                    k = self.isClassPresent(j, 'presell', True)
                    if k: # 如果找到了带presell的类
                        if k.text == '无票':
                            continue
                        elif k.text == '预售':
                            j.click()
                            break
                    else:
                        j.click()
                        break

                price_list = price.find_elements(By.CLASS_NAME, 'select_right_list_item')
                # print('可选票档数量为：{}'.format(len(price_list)))
                for i in self.price:
                    j = price_list[i-1]
                    k = self.isClassPresent(j, 'notticket')
                    if k:  # 存在notticket代表存在缺货登记，跳过
                        continue
                    else:
                        j.click()
                        break
            except:
                raise Exception(u"***Error: 选择场次or票档不成功***")

            try:
                ticket_num_up = box.find_element(By.CLASS_NAME, 'cafe-c-input-number-handler-up')
            except:
                if buybutton_text == "选座购买":  # 选座购买没有增减票数键
                    buybutton.click()
                    self.status = 5
                    print(u"###请自行选择位置和票价###")
                    break
                elif buybutton_text == "提交缺货登记":
                    raise Exception(u'###票已被抢完，持续捡漏中...或请关闭程序并手动提交缺货登记###')
                else:
                    raise Exception(u"***Error: ticket_num_up 位置找不到***")

            if buybutton_text == "立即预订":
                for i in range(self.ticket_num-1):  # 设置增加票数
                    ticket_num_up.click()
                buybutton.click()
                self.status = 3

            elif buybutton_text == "立即购买":
                for i in range(self.ticket_num-1):  # 设置增加票数
                    ticket_num_up.click()
                buybutton.click()
                self.status = 4

    def check_order(self):
        if self.status in (3, 4, 5):
            print('Selection complete. Review any order and payment manually in the browser.')
            self.status = 6
            self.time_end = time()


def validate_config(config):
    from urllib.parse import urlparse
    for key in ('sess', 'price'):
        values=config.get(key)
        if not isinstance(values,list) or not values or any(type(n) is not int or n<1 for n in values):
            raise ValueError(key + ' must be a non-empty list of positive indices')
    if type(config.get('ticket_num')) is not int or not 1<=config['ticket_num']<=6:
        raise ValueError('ticket_num must be between 1 and 6')
    for key in ('damai_url','target_url'):
        url=urlparse(config.get(key,''))
        if url.scheme!='https' or not (url.hostname=='damai.cn' or (url.hostname or '').endswith('.damai.cn')):
            raise ValueError(key + ' must use an HTTPS damai.cn address')
    if not isinstance(config.get('nick_name'),str) or not config['nick_name'].strip():
        raise ValueError('nick_name must be set')

def main():
    import argparse
    parser=argparse.ArgumentParser(description='Historical browser exercise; default mode only validates configuration.')
    parser.add_argument('--config',type=Path,default=Path(__file__).with_name('config.example.json'))
    parser.add_argument('--live',action='store_true',help='Open the live site; current site compatibility is not verified.')
    args=parser.parse_args();config=json.loads(args.config.read_text(encoding='utf-8'));validate_config(config)
    if not args.live:
        print('Configuration valid. Offline check only; no browser or network request.');return
    if config['nick_name']=='example_user':raise SystemExit('Provide your own local configuration before using --live.')
    client=Concert(config['sess'],config['price'],config.get('real_name',[]),config['nick_name'],config['ticket_num'],config['damai_url'],config['target_url'])
    try:
        client.enter_concert();client.choose_ticket();client.check_order()
        input('Press Enter after completing your manual review to close the browser. ')
    finally:
        if client.driver:client.driver.quit()

if __name__=='__main__':main()
