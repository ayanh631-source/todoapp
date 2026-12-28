import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.checkbox import CheckBox
from kivy.graphics import Color,Rectangle
from kivy.core.window import Window
#good method is to create variables in init
#create button in build
#save in built
#**kwargs means a number of items with names will be stored as dictionry items
#*kwargs means a number of items without names will be stored as tuple


class TodoApp(App):
     
    def build(self):
        #1. sab se bara daba
        self.main_layout=BoxLayout(orientation="vertical",
                         padding=10,
                         spacing=10)
                         
        with self.main_layout.canvas.before:
             #Color(0.5,1.7,2.5,2.6) #kaala thoda halka kala
             Color(0.1,0.1,0.1,1) #kaala thoda halka kala
             self.bg=Rectangle(size=self.main_layout.size,pos=self.main_layout.pos)
        #jab size badle
        self.main_layout.bind(size=self.update_bg,pos=self.update_bg)
            
        
        
        #2. Upoar wala hisa - Input+Add Button
        self.top=BoxLayout(size_hint_y=None,height=50,spacing=10)
        self.input=TextInput(hint_text="Write new work",
                             font_size=20,
                             size_hint_x=0.7,
                             multiline=False,
                             background_normal='',
                             background_color=(0.2,0.2,0.2,1),
                             foreground_color=(1,1,1,1))
        
        self.add_btn=Button(text="ADD",
                            size_hint_x=0.3,
                            background_normal='',
                            background_color=(0.2,0.8,0.2,1)) # hara
                            
        
        self.top.add_widget(self.input)
        self.top.add_widget(self.add_btn)
        
        
        #clear all wala hissan
        self.clear_btn=Button(text="clear All",
                              size_hint_y=None,
                              height=40,
                              background_normal='',
                              background_color=(0.9,0.2,0.2,1)) # red
                              
        self.clear_btn.bind(on_press=lambda x:self.list_layout.clear_widgets())
        
        #neecha wala hissan
      
        self.list_layout=BoxLayout(orientation='vertical',
                                   size_hint_y=None,
                                   spacing=5)
       
        
        #jab item add ho ga to is ki height khud hi barhe gi
        self.list_layout.bind(minimum_height=self.list_layout.setter('height'))
        
        #scroll view mein dallo take agar list lambi hoscroll ho sake
        self.scroll=ScrollView()
        self.scroll.add_widget(self.list_layout)
        
        
        self.main_layout.add_widget(self.top)
        self.main_layout.add_widget(self.clear_btn)
        self.main_layout.add_widget(self.scroll)
        
        
        #self.add_btn.bind(on_press=self.add_item)
        self.add_btn.bind(on_press=lambda x:self.add_item())
        
        return self.main_layout     
        
        
        
        
    
    def add_item(self):
        txt=self.input.text
        print("add process")      
        if txt=="":
            return
        #adding new item
        item_layout=BoxLayout(size_hint_y=None,height=50)
        
        #Checkbox banai
        chk=CheckBox(size_hint_x=0.15)
        
        lbl=Label(text=txt,size_hint_x=0.65)

        edit_btn=Button(text="Edit",size_hint_x=0.1,
                       background_normal='',
                       background_color=(0.2,0.5,1,1)) #blue
        
        del_btn=Button(text="Delete",size_hint_x=0.1,
                       background_normal='',
                       background_color=(1,0.4,0.4,1)) #light red
        
        
        
        #delete wala jadoo
        del_btn.bind(on_press=lambda x,item=item_layout: self.list_layout.remove_widget(item))
        
        #edit wala jadoo
        edit_btn.bind(on_press=lambda x,label=lbl,item=item_layout: self.edit_process(label,item))
        
        
        #chkbox waal jadoo
        chk.bind(active=lambda checkbox,value,label=lbl: self.tick_process(label,value))
        
        item_layout.add_widget(chk)
        item_layout.add_widget(lbl)
        item_layout.add_widget(edit_btn)
        item_layout.add_widget(del_btn)
        self.list_layout.add_widget(item_layout)
        
        self.input.text=""
        
    def tick_process(self,label,value):
        if value==True: # agar tick lag gaya
            label.color=(0.5,0.5,0.5,1) # halka gray kar do
            label.opacity=0.5 # halka pheka kar do
        else:
            label.color=(1,1,1,1) #wapis white kardo
            label.opicity=1
        
    def update_bg(self,instance,value):
        self.bg.size=instance.size
        self.bg.pos=instance.pos
    
    def edit_process(self,label,item):
        #label ka text upar input mein daal do
        self.input.text=label.text
        #2 purana item list se mila do 
        self.list_layout.remove_widget(item)
        
    
        
    
TodoApp(title="TodoApp").run()
 
