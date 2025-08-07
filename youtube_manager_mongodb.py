# import pymongo
from pymongo import MongoClient
from bson.objectid import ObjectId


client =  MongoClient("mongodb+srv://youtubepy:youtubepy@cluster0.otaxale.mongodb.net/youtubeManager")

db= client["youtubeManager"]
video_collection=db["videos"]

print(video_collection)

def add_video(name,time):
    video_collection.insert_one({"name":name,"time":time})

def list_videos():
    for video in video_collection.find():
        print(f"ID:{video["_id"]},Name:{video['name']} and Time :{video['time']}")
def update_video(video_id,new_name,new_time):
    video_collection.update_one(
        {'_id':ObjectId(video_id)},
        {"$set":{"name":new_name,"time":new_time}}
        )

def delete_video(video_id):
    video_collection.delete_one({"_id":ObjectId(video_id)})



def main():
    while True:
        print("\n youtube Manager App")
        print("1. List All Videos")
        print("2. Add a new Video")
        print("3. update a new Video")
        print("4. Delete a new Video")
        print("5. Exit the App")
        choice = input("Enter Your choice: ")
        
        if choice=="1":
            list_videos()

        elif choice=="2":
            name=input("Enter The Video Name: ")
            time=input("Enter The Video Time: ")
            add_video(name,time)

        elif choice== "3":
         video_id=input("Enter The Video Id to Update: ")
         name=input("Enter The update Video Name: ")
         time=input("Enter The update Video Time: ")
         update_video(video_id,name,time)
         
        elif choice =="4":
             video_id=input("Enter The Video Id to Delete: ")
             delete_video(video_id)


        elif choice == "5":
            break

        else:
            print("Invalid Choice...")
             


if __name__ == "__main__":
    main()
