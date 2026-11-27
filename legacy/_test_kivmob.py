# http://kivmob.com/tutorials.html

from kivmob import KivMob, TestIds, RewardedListenerInterface
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label

class BannerTest(App):
    """ Displays a banner ad at top of the screen.
    """

    def build(self):
        self.ads = KivMob(TestIds.APP)
        self.ads.new_banner(TestIds.BANNER, top_pos=False)
        self.ads.request_banner()
        self.ads.show_banner()
        return Label(text='Banner Ad Demo')

class KivMobTest(App):
    
    def build(self):
        self.ads = KivMob(TestIds.APP)
        self.ads.new_interstitial(TestIds.INTERSTITIAL)
        self.ads.request_interstitial()
        return Button(text='Show Interstitial',
                      on_release=lambda a:self.ads.show_interstitial())
                      
    def on_resume(self):
        self.ads.request_interstitial()


class RewardedVideoTest(App):
    """ Display a rewarded video ad on button release.
    """

    def build(self):
        self.ads = KivMob(TestIds.APP)
        self.ads.load_rewarded_ad(TestIds.REWARDED_VIDEO)
        # Add any callback functionality to this class.
        self.ads.set_rewarded_ad_listener(RewardedListenerInterface())
        return Button(text='Show Rewarded Ad',
                      on_release=lambda a:self.ads.show_rewarded_ad())

    def on_resume(self):
        self.ads.load_rewarded_ad(TestIds.REWARDED_VIDEO)

if __name__ == "__main__":
    # BannerTest().run()
    # KivMobTest().run()
    RewardedVideoTest().run()

