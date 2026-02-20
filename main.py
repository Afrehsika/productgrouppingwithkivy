from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.properties import ObjectProperty, StringProperty, ListProperty, NumericProperty
from kivy.graphics import Color, Rectangle
import pandas as pd
import os
import sys
from plyer import filechooser

class CellLabel(Label):
    bg_color = ListProperty([0, 0, 0, 0])

class RoundedButton(Button):
    bg_color = ListProperty([0.24, 0.24, 0.24, 1])

class MainLayout(BoxLayout):
    data_grid = ObjectProperty(None)
    df = None
    
    # Stats
    total_count_text = StringProperty("0")
    unique_products_text = StringProperty("0")
    file_info_text = StringProperty("No File")
    
    def show_load(self):
        filechooser.open_file(on_selection=self.load)

    def load(self, selection):
        if not selection:
            return
        
        try:
            file_path = selection[0]
            filename = os.path.basename(file_path)
            self.file_info_text = filename
            
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith('.xlsx'):
                df = pd.read_excel(file_path)
            else:
                self.file_info_text = "Invalid File"
                return
            
            if 'Product Details' in df.columns:
                self.df = df.groupby('Product Details').size().reset_index(name='Count')
                total_count = self.df['Count'].sum()
                unique_count = len(self.df)
                
                self.total_count_text = str(total_count)
                self.unique_products_text = str(unique_count)
            else:
                self.df = df
                self.total_count_text = str(len(df))
                self.unique_products_text = "N/A"
            
            self.display_data()
            
        except Exception as e:
            print(f"Error loading file: {e}")
            self.file_info_text = "Error Loading"

    def show_save(self):
        if self.df is None:
            return
        filechooser.save_file(on_selection=self.save, filters=[("CSV Files", "*.csv"), ("Excel Files", "*.xlsx")])

    def save(self, selection):
        if not selection:
            return
        
        try:
            file_path = selection[0]
            # plyer save_file might return path without extension if user didn't type it
            # check extension
            if not file_path.endswith(('.csv', '.xlsx')):
                file_path += '.csv' # Default to csv
            
            if file_path.endswith('.csv'):
                self.df.to_csv(file_path, index=False)
            elif file_path.endswith('.xlsx'):
                self.df.to_excel(file_path, index=False)
                
        except Exception as e:
            print(f"Error saving file: {e}")

    def display_data(self):
        if self.df is not None and self.data_grid:
            data = []
            
            header_color = [0.2, 0.2, 0.2, 1]
            row_color_even = [0.15, 0.15, 0.15, 1]
            row_color_odd = [0.1, 0.1, 0.1, 1]

            for col in self.df.columns:
                data.append({'text': str(col), 'bold': True, 'bg_color': header_color, 'color': [1, 1, 1, 1]})
            
            for index, row in self.df.iterrows():
                row_color = row_color_even if index % 2 == 0 else row_color_odd
                for col in self.df.columns:
                    data.append({'text': str(row[col]), 'bold': False, 'bg_color': row_color, 'color': [0.9, 0.9, 0.9, 1]})

            self.data_grid.layout_manager.cols = len(self.df.columns)
            self.data_grid.data = data

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class PizzaManApp(App):
    def build(self):
        Builder.load_file(resource_path('layout.kv'))
        return MainLayout()

if __name__ == '__main__':
    PizzaManApp().run()
