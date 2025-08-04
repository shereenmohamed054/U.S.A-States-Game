import turtle
from turtle import Turtle
from turtle import Screen
import pandas
import pandas as pd

cursor = Turtle()
screen = Screen()
score = 0
screen.title(f"U.S. States Game ")
screen.setup(width=700, height=505)
image_file = "blank_states_img.gif"
screen.addshape(image_file)
turtle.shape(image_file)
screen.tracer(0)

states_data = pandas.read_csv("50_states.csv")
states_names = states_data["state"].to_list()
guesses = []
answer_state = screen.textinput(title="Guess the state", prompt="What is a state's name ?")
answer = answer_state.title()

while len(guesses) < 50:
    if answer_state == "Exit":
        missing_guesses = [name for name in states_names if name not in guesses]

        """        for name in states_names:
            if name not in guesses:
                missing_guesses.append(name)"""

        states_dict = pd.DataFrame(missing_guesses)
        states_dict.to_csv("Missing_states")
        break
    if answer in states_names:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_info = states_data[states_data.state == answer]
        x_cor = state_info["x"]
        y_cor = state_info["y"]
        t.goto(x_cor.item(), y_cor.item())
        t.write(answer)
        guesses.append(answer)

    if len(guesses) <= 49:
        answer_state = screen.textinput(title=f"{len(guesses)}/50 correct", prompt="What is another state's name ?")
        answer = answer_state.title()











