# I acknowledge the use of Microsoft Copilot (version GPT-4, Microsoft, https://copilot.microsoft.com/) 
# to review my code to provide feedback so I could make appropriate modifications.

import tkinter as tk
from matchLib import *

#--------------------------------------------------------------------------------------

class Application(tk.Frame):
  
    def __init__(self, master=None):
        tk.Frame.__init__(self, master)
        self.pack()
        self.welcome()

#--------------------------------------------------------------------------------------
# present the user with the welcome screen where they input their favourite team 
  
    def welcome(self):
    
        for widget in self.winfo_children():
          widget.destroy()
        
        self.lblWelcome = tk.Label(self, text="WELCOME TO THE FOOTBALL MATCH TRACKER APP!")
        self.lblWelcome.pack()

        self.lblTeam = tk.Label(self, text="Please Enter Your Favourite Team: \n(The team you wish to input details for...)")
        self.lblTeam.pack()

        self.enterTeam = tk.Entry(self)
        self.enterTeam.pack()
      
        self.btnBegin = tk.Button(self, text="Begin", command=self.start_app)
        self.btnBegin.pack()
    
        self.EXIT = tk.Button(self, text="EXIT", fg="blue", command=root.destroy)
        self.EXIT.pack(side="bottom")

#--------------------------------------------------------------------------------------
# save the favourite team as a variable before sending the user to the main menu
  
    def start_app(self):
        self.fav_team = self.enterTeam.get()
        if not self.fav_team:
          return
        self.main_menu()
#--------------------------------------------------------------------------------------
# create a text area used for when records will be displayed
  
    def text_area(self):
        self.scrollbar = tk.Scrollbar(self)
        self.output_text = tk.Text(self, width = 60, height = 30, yscrollcommand=self.scrollbar.set)
    
        self.scrollbar.config(command=self.output_text.yview)
        self.scrollbar.pack(side="right", fill="y")
        self.output_text.pack(fill="both",expand=True)
        
#--------------------------------------------------------------------------------------
# present the user with the main menu with each options being displayed as a button which is linked to its relavent function
  
    def main_menu(self):
    
        for widget in self.winfo_children():
          widget.destroy()
        
        self.lblMenu = tk.Label(self, text="Please select an option:")
        self.lblMenu.pack()
    
        self.btnAdd = tk.Button(self, text="Add Match", command=self.add_match)
        self.btnAdd.pack()
    
        self.btnView = tk.Button(self, text="View Matches", command=self.view_match)
        self.btnView.pack()
    
        self.btnSort = tk.Button(self, text="Sort Matches", command=self.sort_menu)
        self.btnSort.pack()
    
        self.btnSearch = tk.Button(self, text="Search Matches", command=self.search_menu)
        self.btnSearch.pack()
    
        self.btnStats = tk.Button(self, text="View Statistics", command=self.stats_menu)
        self.btnStats.pack()
    
        self.btnEdit = tk.Button(self, text="Edit Match", command=self.edit_menu)
        self.btnEdit.pack()
    
        self.btnDel = tk.Button(self, text="Delete Match", command=self.delete_menu)
        self.btnDel.pack()
    
    
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.welcome)
        self.btnReturn.pack(side="bottom")
    
#--------------------------------------------------------------------------------------
# add match record by asking the user for all the data
  
    def add_match(self):
    
        for widget in self.winfo_children():
          widget.destroy()
    
        self.lblAdd = tk.Label(self, text="Add a new match!")
        self.lblAdd.pack()
          
        self.lblDate = tk.Label(self, text="Please enter the date in the form dd/mm/yyyy:")
        self.lblDate.pack()
        self.enterDate = tk.Entry(self)
        self.enterDate.pack()
        
    
        self.lblHomeT = tk.Label(self, text="Please enter the home team:")
        self.lblHomeT.pack()
        self.enterHomeT = tk.Entry(self)
        self.enterHomeT.pack()
    
        self.lblAwayT = tk.Label(self, text="Please enter the away team:")
        self.lblAwayT.pack()
        self.enterAwayT = tk.Entry(self)
        self.enterAwayT.pack()
    
        self.lblHomeS = tk.Label(self, text="Please enter the home score:")
        self.lblHomeS.pack()
        self.enterHomeS = tk.Entry(self)
        self.enterHomeS.pack()
    
        self.lblAwayS = tk.Label(self, text="Please enter the away score:")
        self.lblAwayS.pack()
        self.enterAwayS = tk.Entry(self)
        self.enterAwayS.pack()
    
        self.lblStad = tk.Label(self, text="Please enter the stadium visited:")
        self.lblStad.pack()
        self.enterStad = tk.Entry(self)
        self.enterStad.pack()
    
        self.lblDist = tk.Label(self, text="Please enter the distance travelled to the stadium in miles:")
        self.lblDist.pack()
        self.enterDist = tk.Entry(self)
        self.enterDist.pack()
          
        self.lblResult = tk.Label(self, text="Did your team win, lose or draw:")
        self.lblResult.pack()
        self.enterResult = tk.Entry(self)
        self.enterResult.pack()
          
        self.lblRating = tk.Label(self, text="Please rate your team's performance from 1 to 10:")
        self.lblRating.pack()
        self.enterRating = tk.Entry(self)
        self.enterRating.pack()
    
        self.btnSave = tk.Button(self, text="Save Match", command=self.save_match)
        self.btnSave.pack()
          
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")
    
#--------------------------------------------------------------------------------------
# save match data as a record by validating the inputs and adding each variable to a new instance of the Match class 
  
    def save_match(self):
        date = self.enterDate.get()
        homeT = self.enterHomeT.get()
        awayT = self.enterAwayT.get()
        homeS = self.enterHomeS.get()
        awayS = self.enterAwayS.get()
        stadium = self.enterStad.get()
        distance = self.enterDist.get()
        result = self.enterResult.get().lower()
        rating = self.enterRating.get()

        if not validate_score(homeS):
            self.lblError = tk.Label(self, text = "Home score must be a valid non-negative integer!", fg="red")
            self.lblError.pack()
            return

        if not validate_score(awayS):
            self.lblError = tk.Label(self, text = "Away score must be a valid non-negative integer!", fg="red")
            self.lblError.pack()
            return

        if not validate_distance(distance):
            self.lblError = tk.Label(self, text = "Distance must be a valid non-negative number!", fg="red")
            self.lblError.pack()
            return

        if not validate_rating(rating):
            self.lblError = tk.Label(self, text = "Rating must be between 1 and 10!", fg="red")
            self.lblError.pack()
            return

        homeS = int(homeS)
        awayS = int(awayS)
        distance = float(distance)
        rating = float(rating)
      
        match = Match(date,homeT,awayT,homeS,awayS,stadium,distance,result,rating)
        
        with open("matches_Tracker.txt", "a") as f:
            f.write(
                f"{match.date}|{match.homeTeam}|{match.awayTeam}|"
                f"{match.homeScore}|{match.awayScore}|"
                f"{match.stadium}|{match.distance}|"
                f"{match.result}|{match.rating}\n"
            )
    
        self.lblSaved = tk.Label(self, text="Match saved successfully!")
        self.lblSaved.pack()        
    
#--------------------------------------------------------------------------------------
# view matches in the text area using the load_matches and display_match functions 
  
    def view_match(self):
        
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()
    
        for match in matches:
            self.output_text.insert("end", display_match(match) + "\n")
    
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# present the user with the menu for choosing the method of sorting they wish to select and link to the relevant functions 
  
    def sort_menu(self):
        for widget in self.winfo_children():
            widget.destroy()
        
        self.lblSortMenu = tk.Label(self, text="Please select an option:\n\n Sort by:")
        self.lblSortMenu.pack()
    
        self.btnDateAsc = tk.Button(self, text="Date Ascending", command = lambda: self.show_sort_date(False))
        self.btnDateAsc.pack()
    
        self.btnDateDesc = tk.Button(self, text="Date Descending", command = lambda: self.show_sort_date(True))
        self.btnDateDesc.pack()
    
        self.btnRatingAsc = tk.Button(self, text="Rating Ascending", command = lambda: self.show_sort_rating(False))
        self.btnRatingAsc.pack()
    
        self.btnRatingDesc = tk.Button(self, text="Rating Descending", command = lambda: self.show_sort_rating(True))
        self.btnRatingDesc.pack()
    
        self.btnDistAsc = tk.Button(self, text="Distance Ascending", command = lambda: self.show_sort_distance(False))
        self.btnDistAsc.pack()
    
        self.btnDistDesc = tk.Button(self, text="Distance Descending", command = lambda: self.show_sort_distance(True))
        self.btnDistDesc.pack()

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# sort the list by date (depending on the asc or desc order chosen) and display the results 

    def show_sort_date(self, reverse_order):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = sort_date(reverse_order)
        
        for match in matches:
            self.output_text.insert("end", simple_display(match) + "\n")
            
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.sort_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# sort the list by rating (depending on the asc or desc order chosen) and display the results 

    def show_sort_rating(self, reverse_order):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = sort_rating(reverse_order)
        
        for match in matches:
            self.output_text.insert("end", display_match(match) + "\n")
            
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.sort_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# sort the list by distance travelled (depending on the asc or desc order chosen) and display the results 

    def show_sort_distance(self, reverse_order):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = sort_distance(reverse_order)
        
        for match in matches:
            self.output_text.insert("end", display_match(match) + "\n")
            
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.sort_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# present the user with the menu for choosing which statistic to view 

    def stats_menu(self):
        for widget in self.winfo_children():
            widget.destroy()
        
        self.lblStatsMenu = tk.Label(self, text="Please select a statistics option to view:\n")
        self.lblStatsMenu.pack()
    
        self.btnHva = tk.Button(self, text="Home Vs Away Games", command = self.show_hva)
        self.btnHva.pack()
    
        self.btnWinPercent = tk.Button(self, text="Win Percentage", command = self.show_win_percent)
        self.btnWinPercent.pack()
    
        self.btnTotGoals = tk.Button(self, text="Total Goals", command = self.show_total_goals)
        self.btnTotGoals.pack()
    
        self.btnAvgRating = tk.Button(self, text="Average Rating", command = self.show_avg_rating)
        self.btnAvgRating.pack()
    
        self.btnStadVisited = tk.Button(self, text="Stadiums Visited", command = self.show_stad_visited)
        self.btnStadVisited.pack()
    
        self.btnTotMiles = tk.Button(self, text="Total Mileage", command = self.show_total_miles)
        self.btnTotMiles.pack()

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# display the home versus away stats

    def show_hva(self):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()

        home_games, away_games = home_vs_away(matches, self.fav_team)

        self.output_text.insert("end", "Home Games: " + str(home_games) + "\n")
        self.output_text.insert("end", "Away Games: " + str(away_games) + "\n")

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.stats_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# display win percentage stats

    def show_win_percent(self):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()

        percent, no_of_wins = win_percent(matches)

        self.output_text.insert("end", self.fav_team + " had a " + str(percent) + "% win rate\n")
        self.output_text.insert("end", "Winning " + str(no_of_wins) + " out of " + str(len(matches)) + " matches you visited\n")

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.stats_menu)
        self.btnReturn.pack(side="bottom")
     
#--------------------------------------------------------------------------------------
# display total goals stats

    def show_total_goals(self):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()

        tot_goals, tot_team_goals, average_goals = total_goals(matches, self.fav_team)

        self.output_text.insert("end", "You have seen " + str(tot_goals) + " goals in total across all games\n")
        self.output_text.insert("end", "With " + self.fav_team + " scoring " + str(tot_team_goals) + " of those goals\n")
        self.output_text.insert("end", "Averaging at " + str(average_goals) + "% of the total goals you've seen\n")

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.stats_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# display average rating stats

    def show_avg_rating(self):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()

        avg_rating = average_rating(matches)

        self.output_text.insert("end", "You gave " + self.fav_team + " an average rating of " + str(avg_rating) + "/10 across " + str(len(matches)) + " matches seen\n")

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.stats_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# display stadiums visited stats

    def show_stad_visited(self):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()

        stadiums = stadiums_visited(matches)
      
        self.output_text.insert("end", "You have visited the following stadiums:\n")
        for stadium, visits in stadiums:
            self.output_text.insert("end", stadium + ": " + str(visits) + " time(s)\n")

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.stats_menu)
        self.btnReturn.pack(side="bottom")
        
#--------------------------------------------------------------------------------------
# display total distance stats

    def show_total_miles(self):
        for widget in self.winfo_children():
            widget.destroy()
    
        self.text_area()
    
        matches = load_matches()

        total_miles, avg_miles = total_mileage(matches)
      
        self.output_text.insert("end", "You travelled " + str(total_miles) + " miles across " + str(len(matches)) + " matches\n")
        self.output_text.insert("end", "At an average of " + str(avg_miles) + " miles per game\n")

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.stats_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# ask the user for the search term they wish to find 

    def search_menu(self):
        
        for widget in self.winfo_children():
              widget.destroy()
  
        self.lblSearch = tk.Label(self, text="What is it you're looking for (enter search term)?")
        self.lblSearch.pack()
  
        self.enterSearch = tk.Entry(self)
        self.enterSearch.pack()
  
        self.btnSearch = tk.Button(self,text="Search", command = self.search_results)
        self.btnSearch.pack()
  
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# compare search term with data in match records and display results 

    def search_results(self):

        search = self.enterSearch.get().lower()
  
        for widget in self.winfo_children():
            widget.destroy()
        
        self.text_area()
        matches = load_matches()
  
        found = False
      
        self.output_text.insert("end", "\nResults containing: " + search.upper() + "\n\n")
  
        for match in matches:
            if search in match.lower():
                self.output_text.insert("end", display_match(match) + "\n")
                found = True
  
  
        if not found:
            self.output_text.insert("end", "\n---- No matches found! ----")
  
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.search_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# ask the user for the date of the match they wish to edit

    def edit_menu(self):
        
        for widget in self.winfo_children():
            widget.destroy()

        self.lblEditMenu = tk.Label(self, text="Please enter the date of the game you want to edit (in the form dd/mm/yyyy): \n")
        self.lblEditMenu.pack()
      
        self.enterEdit = tk.Entry(self)
        self.enterEdit.pack()

        self.btnEdit = tk.Button(self, text="Edit", command = self.edit_options)
        self.btnEdit.pack()
        
      
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# present the user with the options of which variable to edit from the chosen match

    def edit_options(self):

        self.dateForEdit = self.enterEdit.get()

        for widget in self.winfo_children():
            widget.destroy()
      
        self.lblEditMatch = tk.Label(self, text="Editing the match that took place on: " + self.dateForEdit + "\n\n")
        self.lblEditMatch.pack()
      
        self.btnEditDate = tk.Button(self, text="Edit Date", command = lambda: self.edit_field(0))
        self.btnEditDate.pack()
    
        self.btnEditHTeam = tk.Button(self, text="Edit Home Team", command = lambda: self.edit_field(1))
        self.btnEditHTeam.pack()
    
        self.btnEditATeam = tk.Button(self, text="Edit Away Team", command = lambda: self.edit_field(2))
        self.btnEditATeam.pack()
    
        self.btnEditHScore = tk.Button(self, text="Edit Home Score", command = lambda: self.edit_field(3))
        self.btnEditHScore.pack()
    
        self.btnEditAScore = tk.Button(self, text="Edit Away Score", command = lambda: self.edit_field(4))
        self.btnEditAScore.pack()
    
        self.btnEditStad = tk.Button(self, text="Edit Stadium", command = lambda: self.edit_field(5))
        self.btnEditStad.pack()

        self.btnEditDist = tk.Button(self, text="Edit Distance", command = lambda: self.edit_field(6))
        self.btnEditDist.pack()
      
        self.btnEditResult = tk.Button(self, text="Edit Result", command = lambda: self.edit_field(7))
        self.btnEditResult.pack()
      
        self.btnEditRating = tk.Button(self, text="Edit Rating", command = lambda: self.edit_field(8))
        self.btnEditRating.pack()

        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.edit_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------
# replace the old data with the new data for the chosen variable

    def edit_field(self, index):
        self.index = index

        for widget in self.winfo_children():
            widget.destroy()

        self.lblNewData = tk.Label(self, text="Please enter the new data:\n")
        self.lblNewData.pack()
      
        self.enterNewData = tk.Entry(self)
        self.enterNewData.pack()

        self.btnSaveEdit = tk.Button(self, text="Save Edit", command = self.save_edit)
        self.btnSaveEdit.pack()
      
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.edit_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# save the updated match record

    def save_edit(self):

        new_value = self.enterNewData.get()
          
        matches = load_matches()
      
        for i in range(len(matches)):
            if matches[i].startswith(self.dateForEdit):
                data = matches[i].strip().split("|")

                if self.index in [3,4]:
                    new_value = int(new_value)
                elif self.index in [6,8]:
                    new_value = float(new_value)
                    
                data[self.index] = str(new_value)

                matches[i] = "|".join(data) + "\n"

                break
        save_matches(matches)

        for widget in self.winfo_children():
            widget.destroy()     

        self.lblEdited = tk.Label(self, text="Match edited successfully!")
        self.lblEdited.pack() 
      
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# ask the user for the date of the match they wish to delete

    def delete_menu(self):
        for widget in self.winfo_children():
            widget.destroy()
          
        self.text_area()

        matches = load_matches()
            
        for match in matches:
            self.output_text.insert("end", simple_display(match) + "\n")
          
        self.lblDeleteMenu = tk.Label(self, text="Please enter the date of the game you want to delete (in the form dd/mm/yyyy): \n")
        self.lblDeleteMenu.pack()
      
        self.enterDelete = tk.Entry(self)
        self.enterDelete.pack()

        self.btnDelete = tk.Button(self, text="Delete", command = self.save_delete)
        self.btnDelete.pack()
        
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")
      
#--------------------------------------------------------------------------------------
# locate the chosen match record to remove it from the records 

    def save_delete(self):
              
        self.dateForDelete = self.enterDelete.get()
        
        matches = load_matches()
      
        for i in range(len(matches)):
            if matches[i].startswith(self.dateForDelete):
                del matches[i]
                break
              
        save_matches(matches)

        for widget in self.winfo_children():
            widget.destroy() 

        self.lblDeleted = tk.Label(self, text="Match deleted successfully!")
        self.lblDeleted.pack() 
      
        self.btnReturn = tk.Button(self, text="Return", fg="blue", command=self.main_menu)
        self.btnReturn.pack(side="bottom")

#--------------------------------------------------------------------------------------

root = tk.Tk()
root.title('Football Match Tracker')
root.geometry("475x600")

app = Application(master=root)
app.mainloop()
