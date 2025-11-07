from lib_hero.model.models import *
from lib_hero.model.dto import *

import pytest


def createHero():

    hero = HeroCreate(name = "Matheus", secret_name = "clutchmaster", age = 200)

    assert hero.name == "Matheus"
    assert hero.secret_name == "clutchmaster"

def createTeam():
    team = TeamCreate(
        name = "Team Seven"
    )

    assert address.name == "Team Seven"

def updateHero():

    hero = HeroUpdate(
        secret_name = "clutchmaster"
    )

    assert secret_name == "clutchmaster"
    assert name is None
    assert age is None

def test_hero_with_team():
    
    team = TeamCreate(
        name = "Team Seven"
    )

    hero = HeroCreate(name = "Matheus", secret_name = "clutchmaster", age = 62, team_id = 1)

    assert team.name == "Team Seven"
    
    assert hero.name == "Matheus"
    assert hero.secret_name == "clutchmaster"
    assert hero.team_id == 1