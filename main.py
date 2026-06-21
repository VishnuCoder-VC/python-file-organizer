import os
import shutil


class Organizer:

    def __init__(self, path):
        self.path = path
        
    def organize(self):
        
        if not os.path.exists(self.path):
            print("The specified path does not exist.")
            return
        
        self.create_folders()
        
        extension = {
                'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
                'documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
                'audio': ['.mp3', '.wav', '.aac', '.flac'], 
                'videos': ['.mp4', '.avi', '.mkv', '.mov'],
                'archives': ['.zip', '.rar', '.tar', '.gz']
            }
        
        for file in os.listdir(self.path):
            
            ext = os.path.splitext(file)[-1].lower() 
            
            if ext == '':
                continue
            
            elif ext in extension['images']:
                self.move_file(file, 'images')
                
            elif ext in extension['documents']:
                self.move_file(file, 'documents')
                
            elif ext in extension['audio']:
                self.move_file(file, 'audio')
            
            elif ext in extension['videos']:
                self.move_file(file, 'videos')
                
            elif ext in extension['archives']:
                self.move_file(file, 'archives')
                
            else:
                self.move_file(file, 'others')

    def move_file(self, file, folder):
        shutil.move(os.path.join(self.path, file), os.path.join(self.path, folder, file))            
    
    def create_folders(self):
        folders = ['images', 'documents', 'audio', 'videos', 'archives', 'others']
        
        for folder in folders:
            folder_path = os.path.join(self.path, folder)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)                                
            
        
if __name__ == "__main__":
    
    path = input("Enter the path of the folder to organize: ")
    
    obj = Organizer(path)
    
    obj.organize()
    