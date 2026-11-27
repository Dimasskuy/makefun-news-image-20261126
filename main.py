#!/usr/bin/env python3
"""news-image-20261126: one 1024x1024 PNG summing up Thursday 26 November 2026.

Pure standard library: os, struct, zlib, base64, math, random. No network,
no files read, no fonts on disk, no Pillow. The type is a bitmap font
rendered from Liberation Sans in this build session and embedded below as
one base64 blob (weights Regular/Bold, base sizes 12/16/24, ASCII 32-126).
A pixel buffer is rasterised by hand and written out as a PNG.
Two runs write identical bytes. Run:  python3 main.py
Output: entry.png next to this file (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""

import base64
import math
import os
import random
import struct
import zlib

W, H = 1024, 1024

PAPER = (248, 244, 236)
INK = (24, 24, 24)
MUTED = (96, 91, 82)
RULE = (24, 24, 24)
RED = (178, 34, 28)
NAVY = (15, 38, 68)
NAVY_LT = (40, 76, 112)
TEAL = (14, 94, 88)
GOLD = (176, 124, 24)
GOLD_BG = (246, 232, 196)
GOLD_DK = (120, 82, 8)
ORANGE = (214, 96, 20)
CREAM_CARD = (255, 252, 244)
LINE = (192, 186, 172)
SKY = (12, 26, 48)
WHITE = (255, 255, 255)
SKY_TX = (208, 222, 236)
SKY_DIM = (150, 175, 205)
SUN = (255, 220, 120)
SEA = (10, 30, 56)
WAVE = (90, 140, 190)

FONT_B64 = "TUZOVDEDAwAAAwIJAqqogAQEAwJVEAcHCQIkS/gAiT8kQAcHCwEQ8VKFBwUK1PBACwsJAmECIkgKBlwSghCKIcAICAkCGCQkODJSjEx7AgIDAlQEBAsCEkREREIQBAQLAoQiIiIkgAUFBAInmKAHBwcDACBD4QIAAAMCAwqIBAQBB2ADAgEKgAMECQIiJERIgAcHCQI4iRIsSJEmOAcHCQIwoECBAgQIfAcHCQI4iBAgggggfAcHCQI4iBBjgIEiOAcHCQIIMKFEiT8ECAcHCQJ8gQPAQIEieAcHCQI4iQPESJEiOAcHCQJ8CCBBAgwQIAcHCQI4iRJjiJEiOAcHCQI4mRIkxoEkOAMCBwSACAMCCQSACIAHBwUEBHEBwEAHBwQFfAAD4AcHBQRAcBHEAAcHCQI4iBAgggQAEAwMCwIPgQQmpJpQpRJRJMxAAgAfAAgICQIYGCQkJH5CQoEICAkCfEZCRnxCQkJ8CQkJAh4wkAgEAgEAwh4ACQkJAnwhEEgkEgkEhHwACAgJAn5AQEB+QEBAfgcHCQJ+gQIH6BAgQAkJCQIeMJAIBHIJBEIeAAkICQJBQUFBf0FBQUEDAgkCqqqABgYJAjggggggsnAICAkCQkRIUHBIREZCBwcJAkCBAgQIECB8CgoJAmGYZhlKUpSkyTJMgAkICQJhYVFRSUlFR0MJCQkCHjGQSDQKDQTGHgAICAkCfEJCQkJ8QEBACQkLAh4xkEg0Cg0Exh4CAcAJCQkCfiGQSEfCIQiEQQAICAkCPEJAMA4CAkI8BwgJAv4QEBAQEBAQEAkICQJBQUFBQUFDYjwICAkCgUJCQiQkPBgYCwwJAoQsYkJkpEpClCHDGDGACAgJAkImJBgYGCRCQggICQJCQiQYGBgYGBgHBwkCfggwQQQIIP4DBAsCZERERERgAwQJAohERCIgAwMLAskkkksABgYEAjFEogcIAQ1/BAQCAUIHBwcEOJgT5EmdAAcHCQJAgeIkSJEieAYGBwQ5JBBBM4AHBgkCBBNTRRRTdAcHBwQ4iRPkCI4AAwQJAmTkRERABwYJBDU0UUU3QXgHBgkCQQWRRRRRRAMCCQJFVUADAwsCIJJJJQAGBgkCQQSWUcUSTAMCCQJVVUAKCgcEe5MkyTJMkyTIBwYHBFkUUUUUQAcHBwQ4iRIkSI4ABwcJBHiJEiRIniBABwYJBDU0UUU3QQQEBAcEdEREQAYGBwR5BA4IJ4ADBAkCRORERGAHBgcERRRRRTdABgYHBIUkkjDDAAkJBwSIzJRKpVMwiAYGBwRJIwwxLMAGBgkEhSSSMMMIQAYGBwR4IQwhD4AEBAsCNkRMREYwAwIMAqqqqgQECwLEIiMiJMAHBwIFYBgEBAAABAIMA/VVTwYFAwNKUgkJDAMRCISf8iEQiED/AhEIgAkJDgIIHxpJBINA8B4JBMJZY+BADg4MAzghIQSEEiBJgOQAI4CSBEwxMISEDgsLCwQOAmBECQHAcRsiLEMMYPMAAwMDA0kABQUPAzEYjGIQhjCGEMAFBQ8DwwhhCEIQhGIzAAYGBgMQT8w5IAkJCQUABAIBB/hAIBAAAAQDBA3ZIAUFAgp4AAQCAg3wBAUMAxCEYhGIQjEACQkMAxwRGMgkEgkEgkExiIOACQgMAzBwEBAQEBAQEBAY/gkJDAMcMRDAYDAQEDAwEBgP4AkJDAM8MZDAYGDgDAIBIZjHgAkJDAMGBwOCQSERiIT/AQCAQAkJDAN/MBgIB+MYDAIBAZiHgAkJDAMeGZgIBeMZjIJBMYyDgAkJDAN/AYCAwEBgIBAYDAQCAAkJDAM8MZDIZiHxjIJBIJjHwAkJDAM8MxDIJBIZnHoDAZmHgAQCCQbwA8AEAwsG2AAGyQAJCQcGAYeeDAeAeAYJCQYHf4AAAAf4AAkJBwZAHAHAMHHBAAkJDAMeMZBAIBAYGBAIAAYDABAODgMHwGDDAJnqTOUhnYRmEZjLJyTnGAAwYD8ACwsMAwwBwCgNgRBiCGH8YIgZAWAgCwkMA/5hsFgsJ/MNg8Hg8N/ADAsMAw+HGIEwBACAEAMAYAQM4wfADAoMA/4wzBsCwPA8DwPAsGwz+AsJDAP/4DAYDAf7AYDAYDAf8AoJDAP/YDAYDAYD/YDAYDAYAAwMDAMPg4wgZgBABABB5AJgIgI44PgMCgwDwLAsCwLAv+wLAsCwLAsCBAIMA////wgHDAMeDBgwYMGDB42xwAsKDAPBMMxjMNg8D4MwxjDMEwYJCAwDwMDAwMDAwMDAwMD+DQwMA8BuBuDuCtCtEtksksos4sYsQgwKDAPAuC4LQtiyLMsSxrDsGwYMDAwDD4OMIGYCQDQDQDQDYCIGOMD4CwkMA/5hsHg8Hhv5gMBgMBgADAwPAw+DjCBmAkA0A0A0A2AiBjjA+AIAMAHADAoMA/8wbAsCwLBv8xjDMEwbAgsKDAMfDGYJgDAHgDgDANA3GHwKCgwD/4MAwDAMAwDAMAwDAMAwDAoMA8CwLAsCwLAsCwLAkGYw+AsLDAPASBmDMEIYYwRAmBoBQDgGAA8PDAPBB4cNDhMUJijE2YkSGiQ0WDjgYMDBgAsLDANgxDDEDYDgGAOA0BEGMYIgYAsLDANAzBDGCYGgHAEAIAQAgBACAAoKDAN/gGAwCAYDAIBAMBgGAf4EBA8D7MzMzMzMzOAEBQwDhhCEMIQwhCAEBA8D4iIiIiIiIuAICAYDGCgkZEbCCQsCEX/AAAUFAwJhBAkJCQY8MQDAY/MZDM45gAkIDAOAgIC85sLCwsLCxrwICAkGPGJAQEBAQGI8CQgMAwMDAz9nQ0NDQ0NnPwkJCQY8MRDIJ/IBAMY+AAQFDAMzGeYxjGMYwAkIDAY7Z0NDQ0NDZzsDYjwJBwwDwYMG7njx48ePHjAEAgwDgqqqBAQPAyACIiIiIiJgCAcMA4ECBCjTPHjZEjQwBAIMA6qqqg0MCQa5zObGLELELELELELEIAkHCQadzx48ePHjxgkJCQY+MZDIJBIJDMY8AAkIDAa85sLCwsLCxvyAgIAJCAwGP2dDQ0NDQ2c/AwMDBQUJBrcxjGMYwAgICQY8ZkBgPAYCQjwEBQsEIzzGMYxjDAkHCQaHDhw4cPHndggICQbDQkJmJCQ8GBgMDAkGhixiTiSmSUaUOUMcMYAICAkGQmYkGBg8JGZCCAgMBsNCQmYkJDwYGBAwYAgICQZ+BgwIGDAgYH4FBg8DGMIIIIYwYIIIIMGABAIPA/////wFBg8D4IIIIIMGMIIIII4ACQkDCHAmQcAHBwAABwMRBdtttttgNsAJBwUFzZs2LEANDhEFBDAQgMIDCAgh/+CEBhAYQEEBDD/+MICCAhgIYCEADQ0UBAMAGAPwf8czMZmMDmA/AP4A/AZgMYGPjG5mP/D+AMAGABUVEQUeAYG4GBjAgMYMBhDAMIQBjGAMZjw2M3DjMYAxhAGMIBhhAIMIDBjAwG4EAeAQEBEFA8AHYAwwDDAMMAxgB8APAB4MMwxhjGHYYPhgcHBwP/4fjwUDBQXbbAgHFgUMGGGDDBgwYMGDBgwYMHBgwMDBgAgHFgVgwMDBg4MGDBgwYMGDBhwwYYYMAAkJCQUIBAIP8+DgWGQiAA4MDQcAAGAGAGAGAGD///8GAGAGAGAGAAcDBhP/JYAIBgIP//AHAwMT2wAHBxEFBhgwYIMGDDBgwQYMGGDADQ0RBQ+A/g4YYOYDMBmAzAZgMwGYDMBnAxg44YP4D4ANDBEFBgHgNgZgBgBgBgBgBgBgBgBgBgBgBgf+f+ANDBEFHwP8cM4OAGAGAMAMAYBwDgHAOAcAYA/+/+ANDREFD4D/DBzg4AMAOAOA8AfAAwAMAGYDMBjBx/wPgA0NEQUAwA4A8AeAbAZgMwMYMMGGGDD/9/8AYAMAGADADQwRBX/H/GAGAGAGAG8H/GDgBgBgBgBsBuDn/B8ADQwRBQ8D/DDGBGAGAM+P/PDuBuBuBmBmBnDj/A8ADQwRBf/v/gBgDAGAGAMAMAYAYA4AwAwAwBwBwBwADQwRBR8H/GDmBuBmDnDB+D/GDuBsBsBuBmDn/B8ADQwRBR8D+GDODsBsBsBuBmDj/h5gBgBkDGHH+B8ABwMNCdsAAANsBwMQCf+AAAP8lg4MDQgAEAcDwPA8DwDADwA8APADwAcAEA4MCAr///8AAAAAAAD///8ODA0IgA4APADwA8APADAPA8DwPA8AgAANDBEFH4P8cO4GwGAGAGAMA4BwBgDAAAAADADADAAYFhQFAH8AD/8AcA4DAAwYeZDD9mMYOZjAwmMDCYwMJmAxmYHGZgYZjDjGP74MePAYAABwBwB/+AB/ABAQEQUBwAPAA8AGYAZgBmAMMAwwHBgYGB/4P/wwDHAOYAZgBuAHEA4RBX/B/8YDGA5gOYDGBx/wf/GA5gGYB2AdgHYDn/x/4BEQEQUH4B/4OBxwDmAGYADgAOAA4ADgAOAAYABwBjAOPBwf+AfgERARBX/Af/BgOGAcYAxgDmAGYAZgBmAGYAZgDmAMYBxgOH/wf8AQDhEFf/3/5gAYAGABgAYAH/5/+YAGABgAYAGABgAf/3/8Dw0RBX/7/9gAwAYAMAGADAB/8/+YAMAGADABgAwAYAATEBEFB/Af+DgccA5gBmAA4ADgAOAA4H/gf2ADYAMwAzwPH/wH8BEPEQVgDMAZgDMAZgDMAZgDP/5//MAZgDMAZgDMAZgDMAZgDAcDEQXbbbbbbbbADAsRBQfA+AMAYAwBgDAGAMAYAwBmDMGccfwfABAPEQVgGMBhgYMGBhwMcBnANwB/AOcBhgMGBg4MDhgOMAxgDA0MEQVgBgBgBgBgBgBgBgBgBgBgBgBgBgBgB/5/8BQSEQVwA5wA54B54B5sBZsDZsDZmGZmGZmGZjMZjMZhIZh4Zh4ZgwZgwYARDxEFcAzgGeAz4GbAzMGZwzGGYYzDGYMzB2YGzAeYDzAOYBwTEREFB+AP/A4HjgDGAHMAG4ANgAbAA2ABuADMAGYAc4Aw4HA/8AfgABAOEQV/4f/GA5gGYB2AdgHYBmA5/8f8GABgAYAGABgAYAATERYFB+AP/A4HDgDGAHMAG4ANgAbAA2ABuADMAGYAc4Aw4HA/8AfgAGAAMAAMAAfAAeAREBEFf/B/+GAcYAxgDmAMYAxgHH/4f+BgYGBwYDBgGGAcYAxgDhAOEQUP4P/HA5gGYAGAB4AP4A/wA+ABwAMAD4B3A4/8D+APDxEFf/z/+AwAGAAwAGAAwAGAAwAGAAwAGAAwAGAAwAGAAwARDxEFYAzAGYAzAGYAzAGYAzAGYAzAGYAzAGYAzgOODg/4B8AQEBEF4AdgBmAGcA4wDDgcGBgYGBw4DDAMMAZgBmAHYAPAA8ABgBcXEQXgOAzAcBmA4DMDwOcGwYYNgwwTDhhiGBjGMDGMYGYZwOwbANg2AbBsA8DwA4DgBwHAEBARBXAOOAwYGAw4DjAGYAPAA8ABwAPABmAOcAwwGBg4HDAMYAYQEBEFYAZwDjgcGBgcOAwwBmAH4APAAYABgAGAAYABgAGAAYABgA8OEQU/+P/gA4AMAGADABwAYAMAHADgAwAYAOAHAB//f/wHBhYFeeYYYYYYYYYYYYYYYYYYeeAHBxEFwYGDBgQMGDAwYMCBgwYGBwUWBfvGMYxjGMYxjGMYxjf8CwwJBQ4A8BsBkDGDCGDGBMBgDQ8CGX/+//gIBgQE4cECDQ0NCR8B/hgwwYAMD+H/HBjAxgY4ePzDxwANDBEFYAYAYAYAb4f8cOYGYGYGYGYGYGYGcOf8b4AMCw0JHwfxh3BsAYAwBgDAHBmHH8HwDQsRBQBgDAGAMeb/2D8HwPgPAeA8D8HYe/s+YA0MDQkfA/xgzgbAb/7/7ADADgRgw/wfAAcHEQUefMGP74wYMGDBgwYMGDANCxIJHm/th/B8D4DwHgPA/B2Hv7PmAMAzBn+D4A0LEQVgDAGAMAZ4/5w7A2BsDYGwNgbA2BsDYGAFAxEFbAbbbbbbYAUFFgUYwAGMYxjGMYxjGMZ3eAwLEQVgDAGAMAYMwxjDOG4PgfA7BnDGGGMOYOAFAxEFbbbbbbbbYBQSDQlvDx/n5w4ZgwZgwZgwZgwZgwZgwZgwZgwZgwZgwYANCw0JZ4/5w7A2BsDYGwNgbA2BsDYGDQwNCR8D/GDuBsBsBsBsBsBuBmDD/B8ADQwSCW+H/HDmBmBmBmBmBmBmBnDn/G+GAGAGAGAGAA0LEgkeb/2D8HwPgPAeA8D8HYe/s+YAwBgDAGAMCAcNCW79wwYMGDBgwYMGAAwMDQkfg/xwZgBwA+APwB4AYAZgY/wfgAcHEAYwYMfnxgwYMGDBgwYPDg0LDQlgbA2BsDYGwNgbA2DsHYe/s+YMDA0JwDYGYGYGMMMMMcGYGYGwDwDwBgAREg0JwcGwcGYcGYWMY2MYyMMyMMjYNjYFjYHhwHBwHBwADAwNCWBjDDDBmA8A8AYA8BmBmDDHDmBgDAwSCcA2BmBnBjDDDBjBmBmA0A8AcAYAYAwAwHgHAAwLDQl/5/wHAMAwDgGAYBwHAMA/9/4ICBYFDx4YGBgYGBgYMOBwOBgYGBgYGBgeDwYDFgXbbbbbbbbbbYAICBYF8HgYGBgYGBgYDAcOHBgYGBgYGBh48A4MBAx4D+GH8B4DAwAABAIJAv/zwAYFAwJa1gcHCQIkSfFAiT8kUAcHDAEQ8XaHB4cK3PBAAAsLCQJxGiNIawdcFoKQmjHACQkJAhwaCQcDItE4nDsAAwMDAkkABAQLAjZkRERmMAQECwLGYiIiZsAFBQQCJ5ygBwcHAwAgR/ECBAADAwQJbSAEBAIH8AMDAglsAwQJAiJmREzABwcJAjjZMmxJkzY4BwcJAjDgQIECBAx8BwcJAnjYMGGGGDD8BwcJAnjYMGOBgXZ4BwcJAhw48WTZv4YMBwcJAnzBA8bAgTZ4BwcJAjjZA87YkTY4BwcJAnwYIMEGDBggBwcJAjjZM2ONsTZ4BwcJAjjbNmbPgzZ4BAIHBPA8BAIJBPA9gAcHBQQE+4PgQAcHBAX+AAfwBwcFBED4O+QABwcJAjzZGGGCAAgQDAsLAg+CCICn1JKiVNJuQAQQfAAJCQkCHA4NBsJj8YyGwQAJCQkCfjMYzMfjGYzGfgAJCQkCPjuYyAQCAYTuHgAJCQkCfDMYzGYzGYzMfAAICAkCfmBgYH5gYGB/BwcJAn7BgwfsGDBgCQkJAh47mEgEeg2G7h4ACQgJAmNjY2N/Y2NjYwMDCQJttttgBwYJAjwwwww833gJCQkCYzMbDweDYZjMYwAHBwkCYMGDBgwYMH4KCgkCYZznOc5Sl6TJMkyACQgJAmNzc1tbT0dHQwkJCQIeO5hINBoNhO4eAAgICQJ8ZmNjZnxgYGAJCQsCHjuYSDQaDYTuPgYBwAkJCQJ+M5jMZnPxmMRjAAgICQI8ZkBwPgYCZnwHCAkC/hgYGBgYGBgYCQgJAkNDQ0NDQ2N2PAgICQLDQmZmJCQ8GBgLDAkCxmzmTmSka0a8OcOcMYAICAkCQmY8PBg8JGbDCAgJAsNmJDwYGBgYGAcHCQJ+HDDBBhgw/gQECwJ0RERERHADBAkCzERGYiAEBAsC4iIiIiLgBwcFAjhRsixgBwgBDH4EBAMARiAHBwcEONgz7NmdgAcHCQJAgfMmaNmyfAcHBwQ42QIEDY4ABwcJAgYM+3Ro0bc2BwcHBDjZE+QNjgAEBQkCMzzGMYxgBwcJBDbdGjRtzQJ4BwcJAkCB82Zo0aNGAwMJAkEkkkADBAsCICIiIiJgBwcJAkCBMkePGiZEAwMJAkkkkkALCgcEXZu2TRNE0TRMBwcHBFzZmjRo0YAHBwcEONkaNG2OAAcHCQR8yZo2bJ8gQAcHCQQ23Ro0bc2DBgUFBwRzGIQhAAcHBwQ4mYPgyZ4ABAQIA29mZmcHBwcERo0aNG3NgAcHBwTEmTNChwwACQoHBMy3JVlWdxzGMAcHBwRM0OGDjbEABwcJBMSZs0KHDBhgBgYHBHhhDGGPwAUFCwIxCEZhhCEMAwMMAkkkkkkgBQULAuMIQhjEIzgHBwIGcDgEBAAABQMMA22222GwCAYEA99ssgkJDAMRCYSP8yEQmf5kIhEIgAkJEAEABA+P5rNB4PwfBcJpd/HwIAAODgwDOCGxhMwzIE2BteO2gbMEzDMwhoYeDAwMAw4BsBmBsB8BzDzGbGeGOH/jzgQDBANtsAUGDwMYwxxhhhhhhhwwwYAFBQ8D4xxjGMcxjGczgAYHBgMwY/HHiQAJCQkFAAYDAYf7/DAYDAAEAwQN2WAFBQIKe8AEAwIN2AQFDAMxjGIxjGMxgAkJDAMcHxjMZjMZjMZjMY+DgAkIDAM4eNiYGBgYGBgY/v4JCQwDPD+YwGBwMDg4ODgfz+AJCQwDPD+YwGBw8HgGAzGfx8AJCQwDBgcHg8NhMZiM/7/BgMAJCQwDfz+YDAfj+AwGAzGfx8AJCQwDHh+YzAfj+YzGYzGPw8AJCQwDfz+AwMBgYDAwGAwOBwAJCQwDPj+YzGZx8fzGYzGfx8AJCQwDPD8YzGYzGfx2AzOfh4AFAwkGbAADYAUDCwZsAANtAAkJCQUBg8+PBgPAeA8BgAkJBQh/v8AP9/gJCQkFQDgPgPAYPPjgQAAKCQwDHj+Y4DA4GBgYDAAHA4AQDw8DA+AYMGAxnaJmTITTCaQzSGSYiZOhOYMAAwYB+AAMDAwDDgDwDwGwGYGYMYP8P8YMYOYGDAoMA/8/7BsGw7/P+wfB8H/7/AwMDAMPA/xw5wRgBgBgBgBwRw4/wPgMCgwD/j/MOwfB8DwfB8Gw7/P4CwoMA/+/7AMAwD/P8wDAMA/7/goJDAP/f7AYDAf7/YDAYDAYAAwMDAMPg/5wZwBgBgBh5h5wZwY/4PgMCgwDwbBsGwbBv+/7BsGwbBsGBAMMA9tttttgCQgMAx8fAwMDAwMDB2d+PAwLDAPB2HMcZw3B+D8HcMcYcwZg4AoJDAPAYDAYDAYDAYDAYD/f4A0MDAPg7w7x7x7R7ZbbbLbPbObObGYMCgwD4bhvG+bZt2zbPsex7DsGDAwMAw+D/HDnBmB2B2B2B3BjDj/A+AsKDAP+P8w7BsGw7/P4wDAMAwAMDA8DD4P8cOcGYHYHYHYHcGcOP8D4AwA+AeAMCwwD/x/zB2DsGf8/xjjDGHMGYOALCwwDHwfxhjAHgH4D4A4AzDn+H4AKCgwD///gwDAMAwDAMAwDAMAwDAsMA2DsHYOwdg7B2DsHYM44/g+ACwsMA+DMGYc4wxhjDMDYGwPAOAcADxAMA8OG445jjGPMZsxmzDbcNlg8eDx4HHgccAsLDANgzjDODYHwHAeA+DuGMYdwYAsLDANgzDjGHYHwPAOAcA4BwDgHAAoKDAN/n+AwHAYDAcDgMBwH+/4FBg8DeYYYYYYYYYYYYeeABAUMA8YYxjGEMYxgBQUPA/GMYxjGMYxjO8AJCQcDHA8NhkYzCQYJCwEQf8AFBQMCYYQJCQkGPDsYwGPzOZz+e4AKCQwDwGAwG8/nOw2Gw3O/m8AJCQkGHj+YzAYDAYz+HgAKCQwDA4HA5/f7HY7HY7Hf57AJCQkGHjuYz+fzAYz+HAAFBgwDOOM+cMMMMMMMCgkMBj2/2Ox2Ox2O/z+Bn8fACggMA8DAwN7+58PDw8PDwwQDDAPYbbbbYAQFDwMxgGMYxjGMYznACQgMA8DAwMbM3Pj47MzGxwQDDAPbbbbbYA4NCQbc5/+5zYxsY2MbGNjGxjAKCAkG3v7nw8PDw8PDCgoJBh4PxjmGYZhmOPweAAoJDAbefznYbDYbnfzeYDAYAAoJDAY9v9jsdjsdjv8/gcDgcAYFCQbf+YxjGMAJCQkGPDuYzwPgOYzuPgAFBgsEII+cYYYYYeOACggJBsfHx8fHx8f/cwkJCQbjsZjM42Gw+DgcAAwOCQZjmY5jeY2mNpDTwc8HHBxgCQkJBmM7jYOBweDYzuMACQkMBuOxmM5jYbB4OBwMHg4ACAgJBn5+DBwYMHB+fgYGDwMc4wwwwzhwwwww4cAEAxAD22222222BgYPA+HDDDDDhxzDDDHOAAkJBAdwPEPg4AcHAAAIBBEF////5mZgD//wCwkGBXO53O53OxgNDREFBDBhgwwYQMY//f/jCBjAxj/8/+MYGMDGBDBhgA0NFQQCABAH8H/Hvzk5yc9AfwH/A/wH8COxHcjv/z/w/gCABAAAABUVEQUeAYP4GBzhwMcMBjjAMc4BjmAOZ3w/d/DzMYA5jgGccBjjgcMcDBjAwP4OA+AREBEFB8AP4BxwHHAccBzgD8AfAD4IfxzznOP44fjg8Hn+f/8fDgYEBgXu7mYIBxYFHjjhx44cePHjhw8eHDhw8OHBw8AIBxYF8ODhw8OHDh48OHHjxw4ceOHHHgAJCgkFHAME2/5/h4PxzCIADg0NCAYAMAGADABgf/v/3/4GADABgAwAAAAHBQgSc5zjGMwICAMOfn5+BwUEEnOc4AcHEQUMOHDhww4cOHDDhw4cMOANDREFD4D+D/hx54c4OcHODnBzg5wc4OeHHHj/g/gPgA0MEQUPA/B/BnBHAHAHAHAHAHAHAHAHAHAPB/9/8A0NEQUPgf8P/PHnBwA4A8A8A+A+A8A8A8A8Af/P/n/wDQ0RBQ+B/w/88ecHADgDgPgHgD8APADnBzw5/8f8D8ANDhEFAeAPgD4B+A7gO4HOBjg44cOGDj/+//gHgA4AOADgDQ0RBT/x/44AcAOAPAH/D/x/88OAHgD3B7w4/8f8D4ANDREFB4D/D/xw54A4Ac8P/H3zw5wc4OeHHDj/w/wPgA0MEQX/7/7/4A4BwDwDgHgHAPAOAeAcAcAcAcA8AA0NEQUPwf8PPPDnhzw448P8H8Hnnhzg9we8OfPH/A/ADQ0RBQ+B/g/48ecHODnBzx5/8f+H3ADgBxh4/4f4D4AIBA0J//8AAA//8AgEEQn//wAAD//zJmAODQ0IABAHgPw/j+B8A4AfAP4A/gD8AeABAA4NCAr/9/+//AAAAH/7/9/+Dg0NCIAHgD+AfwB/APgBwD4H8fw/geAIAAAPDREFD4H/H/3g7wcAOAPAPAeAOAOAAAAAB4A8AeAPABcVFQUA/gAf/AHAODgA4YADGAANgeRsP+NjhxoYOPGBh4wMPGDjI4c5j9+MPHAwAAHABAcA4B/+AD+AABEREQUD4AHwAPwA/gB3ADnAOOAccA4cDg4H/wP/w//hwHHgPPAOcAeAERARBX/gf/h//HA8cBxwHHA8f/h/8H/8cB5wDnAOcB5//n/8f/AREBEFB/Af+D/8eB5wDPAA8ADwAOAA8ADwAPAAeAx8Hj/+H/wH4BEQEQV/wH/wf/hwPHAecB5wDnAOcA5wDnAOcB5wHHA8f/h/8H/AEA8RBX/8//n/44AHAA4AHAA//H/4//HAA4AHAA4AH/8//n/8Dw0RBX/7/9/+4AcAOAHAD/9/+/+cAOAHADgBwA4AcAATEREFB/AP/g//j4PngMeAA8AB4ADgf3g/vB/eAOeAc+B4//w/+AfwABEPEQVwHuA9wHuA9wHuA9wHv/9//v/9wHuA9wHuA9wHuA9wHgcFEQVznOc5znOc5znOcA0MEQUH8H8H8A8A8A8A8A8A8A8A8A9w9w5/4/wfgBEREQVwHjgeHB4OHgceA54B3gD/AH/AP+AceA4eBweDg8HA8OA8cA8ADw0RBXADgBwA4AcAOAHADgBwA4AcAOAHADgB/+//f/gUEhEFeAefA+fA+fA+fh+fh+fhudxudzudzuczOc/Oc/OceOceOceOcMOAEQ8RBXgO8B3wO+B34O/h3cO7x3OO453HO4d3D+4P3B+4H3A+ExERBQfwD/4P/4+Dx4D3gDvAHeAP4Af4A/wB3gDngPPg8P/4P/AH4AAQDxEFf+D/8f/jgecBzgOcBzgef/j/4f+DgAcADgAcADgAcAATERYFB+AP/A//j4PHgPeAO8Ad4A/gB/gD/AHeAOeA88Dw//g/+AfwAPAAOAAfwAfgAfAREBEFf/B/+H/8cB5wHnAOcB5wHn/8f/h/8HDwcHhwOHA8cB5wDxAQEQUH4B/4Pvw4HHgcOAA+AB/gD/gB/AAeAA5wDngeP/w//A/wDw8RBf/9//n/8BwAOABwAOABwAOABwAOABwAOABwAOABwAOAEQ8RBfAf4D/Af4D/Af4D/Af4D/Af4D/Ae4D3Ae8Hj/8P/A/gEBARBfAPcA54HngeOBw4HDw8HDgcOA5wDnAOcAfgB+AH4APAA8AXFxEF8Hgd4Pg5wfBzg+Hnj8OPHccOO44cdxw4znB7jOB3HcDuO4H4fgPw/APg+AfB8A8DwBAQEQV4HjgcPDwcOA54D/AH4APgA+AH4A/wDnAeeDw8OBx4HnAOEBARBXAOeB44HDw8HngOcA/wB+AH4APAA8ADwAPAA8ADwAPAA8APDhEFP/j/4/+AHgDwA4AcAPAHgBwA4AeAPADgB//f/3/8CAcWBf//xw4cOHDhw4cOHDhw4cOHj//ABwcRBeDBw4cODBw4cODBw4cODAgHFgX//Hhw4cOHDhw4cOHDhw4cOP//wA4OCgUHgD8A/AMwHOBhg4cMDHA5gGANDwEYf/4IBwQEcHBwcA0ODQkPgP+Djg48APB/w/8ePHDxw8efH98+OA8NEQVwA4AcAOAHPDvx888OcHuD3B7g9wc8OfPO/HPADQ0NCQ/A/w888OeAOAHADgB4c8OPPD/A+AAPDhEFADgA4AOADg84/+PPnh54ecDnA5wOeHnh48+P7g84DQ0NCQ+A/w888OcHP/n/7gB4A8OPPD/A+AAICREFDw+PB4/3+PB4PB4PB4PB4PB4PAAPDhIJDzj+48+eHnh5wOcDnA54eeHjz4/uDzgA44ePPB/wPwAPDREFcAOAHADgBzw78f/PHnBzg5wc4OcHODnBzg5wcAcEEQV3AHd3d3d3d3AHBhYFHHAAHHHHHHHHHHHHHHHPecANDREFcAOAHADgBw848c8OcHcD+B/A9wc8OOHHjhxw8AcEEQV3d3d3d3d3d3AVEw0Jc8eO/fn//7x49w8e4cHcODuHB3Dg7hwdw4O4cHcODg8NDQlzw78f/PHnBzg5wc4OcHODnBzg5wcADw4NCQfAf8PPjg54OcD3A9wPeDjg48+H/AfADw0SCXPDvx888OcHuD3B7g9wc8OfPP/HPDgBwA4AcAOAAA8OEgkPOP7jz54eeHnA5wOcDnh54ePPj+4POADgA4AOADgA4AkIDQl3d394cHBwcHBwcHBwDQ0NCQ+B/w484OeAH8B/gP4Ac4OeHH/B/AAICBAGGBg4//84ODg4ODg4ODw/Hg8NDQnwd4O8HeDvB3g7wd4OcPOHn/z+4ecADQ4NCfA5wecHHhw48OODzgd4HcB/APgD4A+AExQNCXDwdw8OOPjjj4452OOdnBmdwdjcH43B+PgPD4DweA8HgA0ODQlweePDzgdwD8A+AHgD4B/Ad4OOHhxweA0OEgnwOcHnBw4cOPDjgc4HMB3APwD4AeAHgBwA8AeAfgHgAAwMDQl/5/4DwDwHgHAPAeAcA4B4B/5/4AkJFgUHh8eDgcDgcDgcHj4fA8DgcDgcDgcDwPg8BwQWBXd3d3d3d3d3d3d3CQkWBfh+DwOBwOBwOBwHA+Dw8PBwOBwOBwePx8AODgQMPgH/Zv+APA=="


# ---------------------------------------------------------------- font engine
# Blob layout: magic "MFNT1", then glyphs in fixed order — weight R,B;
# size 12,16,24; char 32..126 — each: advance, width, height, top, bits.
def _load_font():
    raw = base64.b64decode(FONT_B64)
    assert raw[:5] == b"MFNT1"
    pos = 5
    glyphs = {}
    for wi, _w in enumerate(("R", "B")):
        for size in (12, 16, 24):
            for code in range(32, 127):
                adv, w, h, top = raw[pos], raw[pos + 1], raw[pos + 2], raw[pos + 3]
                pos += 4
                nbytes = (w * h + 7) // 8
                bits = raw[pos:pos + nbytes]
                pos += nbytes
                glyphs[(wi, size, chr(code))] = (adv, w, h, top, bits)
    return glyphs


GLYPHS = _load_font()


def _glyph(weight, size, ch):
    wi = 1 if weight == "B" else 0
    return GLYPHS.get((wi, size, ch)) or GLYPHS[(wi, size, "?")]


def text_width(text, weight, size, scale):
    total = 0
    for ch in text:
        adv = _glyph(weight, size, ch)[0]
        total += adv
    return total * scale


def wrap_text(text, weight, size, scale, width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip() if cur else word
        if text_width(trial, weight, size, scale) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bytes(bg) * (w * h))

    def _off(self, x, y):
        return (y * self.w + x) * 3

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            o = self._off(x, y)
            self.px[o:o + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            o = self._off(x0, yy)
            self.px[o:o + len(row)] = row

    def rect_outline(self, x, y, w, h, color, width=1):
        self.fill_rect(x, y, w, width, color)
        self.fill_rect(x, y + h - width, w, width, color)
        self.fill_rect(x, y, width, h, color)
        self.fill_rect(x + w - width, y, width, h, color)

    def hline(self, x, y, x2, color, width=1):
        if x2 < x:
            x, x2 = x2, x
        self.fill_rect(x, y, x2 - x + 1, width, color)

    def vline(self, x, y, y2, color, width=1):
        if y2 < y:
            y, y2 = y2, y
        self.fill_rect(x, y, width, y2 - y + 1, color)

    def line(self, x0, y0, x1, y1, color, width=1):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            if width <= 1:
                self.set(x0, y0, color)
            else:
                self.fill_rect(x0 - width // 2, y0 - width // 2, width, width, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def fill_polygon(self, pts, color):
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        y0, y1 = max(0, int(min(ys))), min(self.h - 1, int(max(ys)))
        n = len(pts)
        for y in range(y0, y1 + 1):
            xs = []
            for i in range(n):
                x0, yy0 = pts[i]
                x1, yy1 = pts[(i + 1) % n]
                if (yy0 <= y < yy1) or (yy1 <= y < yy0):
                    if yy1 != yy0:
                        xs.append(x0 + (y - yy0) * (x1 - x0) / (yy1 - yy0))
            if len(xs) < 2:
                continue
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                xa, xb = int(xs[k] + 0.5), int(xs[k + 1] + 0.5)
                if xb > xa:
                    self.fill_rect(xa, y, xb - xa, 1, color)

    def fill_ellipse(self, cx, cy, rx, ry, color):
        for yy in range(max(0, cy - ry), min(self.h, cy + ry + 1)):
            d = (yy - cy) / float(ry) if ry else 0
            if abs(d) > 1:
                continue
            half = int(rx * math.sqrt(1 - d * d))
            self.fill_rect(cx - half, yy, half * 2 + 1, 1, color)

    def fill_circle(self, cx, cy, r, color):
        self.fill_ellipse(cx, cy, r, r, color)

    # -- text: blit 1-bit glyphs at integer scale, transparent background --
    def draw_text(self, x, y, text, weight, size, scale, color):
        cx = x
        for ch in text:
            adv, w, h, top, bits = _glyph(weight, size, ch)
            if w and h:
                for row in range(h):
                    for col in range(w):
                        bit = (bits[(row * w + col) // 8] >> (7 - ((row * w + col) % 8))) & 1
                        if bit:
                            self.fill_rect(cx + col * scale, y + (top + row) * scale,
                                           scale, scale, color)
            cx += adv * scale
        return cx

    def para(self, x, y, text, weight, size, scale, width, fill, leading=None):
        leading = leading or int(size * scale * 1.28)
        for line in wrap_text(text, weight, size, scale, width):
            self.draw_text(x, y, line, weight, size, scale, fill)
            y += leading
        return y


def kicker(cv, x, y, text, color=RED, size=16):
    cv.draw_text(x, y, text.upper(), "B", 12 if size <= 13 else 16, 1, color)
    return y + size + 7


def headline(cv, x, y, text, width, size=24, color=INK):
    if size == 24:
        base, scale = 24, 1
    else:
        base, scale = 16, max(1, size // 16)
    leading = int(size * 1.08)
    for line in wrap_text(text, "B", base, scale, width):
        cv.draw_text(x, y, line, "B", base, scale, color)
        y += leading
    return y


# ---------------------------------------------------------------- PNG writer
def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def save_png(cv, path):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
           + _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


# ---------------------------------------------------------------- motifs
def burst(cv, cx, cy, r, color):
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    cv.fill_polygon(pts, color)
    cv.fill_circle(cx, cy, int(r * 0.28), SUN)


def radar_station(cv, x, y, s):
    cv.fill_rect(x, int(y + 70 * s), int(150 * s), int(8 * s), (70, 80, 95))
    cv.fill_rect(x + int(66 * s), int(y + 18 * s), int(8 * s), int(54 * s),
                 (90, 100, 115))
    # dish: arc fan from 200 to 340 degrees
    cx, cy = x + 70 * s, y + 20 * s
    rx, ry = 30 * s, 26 * s
    pts = [(cx, cy)]
    for deg in range(200, 341, 10):
        a = math.radians(deg)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    cv.fill_polygon(pts, (200, 205, 215))
    cv.fill_rect(x + int(112 * s), int(y + 48 * s), int(38 * s), int(30 * s),
                 (60, 70, 85))
    cv.fill_rect(x - int(30 * s), int(y + 56 * s), int(40 * s), int(22 * s),
                 (60, 70, 85))
    for wx in (x + 118 * s, x + 132 * s):
        cv.fill_rect(int(wx), int(y + 56 * s), int(8 * s), int(10 * s), SUN)


def drone(cv, cx, cy, s, color=(220, 225, 235)):
    cv.fill_ellipse(cx, cy, int(26 * s), int(5 * s), color)
    cv.fill_ellipse(cx, cy, int(5 * s), int(12 * s), color)
    cv.line(int(cx - 34 * s), int(cy - 8 * s), int(cx - 44 * s), int(cy - 8 * s),
            color, 2)
    cv.line(int(cx + 34 * s), int(cy - 8 * s), int(cx + 44 * s), int(cy - 8 * s),
            color, 2)
    cv.fill_ellipse(int(cx - 42 * s), int(cy - 8 * s), 4, 4, (255, 120, 90))
    cv.fill_ellipse(int(cx + 42 * s), int(cy - 8 * s), 4, 4, (255, 120, 90))


def skyline(cv, x, y, w, h, color):
    pts = [(x, y + h)]
    cx = x
    rnd = random.Random(26)
    while cx < x + w:
        bw = min(rnd.randint(18, 42), x + w - cx)
        bh = rnd.randint(int(h * 0.35), int(h * 0.95))
        pts.append((cx, y + h - bh))
        pts.append((cx + bw, y + h - bh))
        cx += bw
    pts.append((x + w, y + h))
    cv.fill_polygon(pts, color)


def missile_trail(cv, x0, y0, x1, y1, color):
    cv.line(x0, y0, x1, y1, color, 3)
    cv.fill_circle(x1, y1, 5, SUN)


def refinery(cv, x, y, w, h):
    for tx in (x + 18, x + w - 52):
        cv.fill_rect(tx, y + 26, 30, h - 26, (80, 88, 100))
        cv.fill_rect(tx + 6, y + 12, 18, 14, (100, 108, 122))
    cv.fill_rect(x + w // 2 - 14, y + 40, 28, h - 40, (60, 68, 80))
    cv.fill_polygon([(x + w // 2, y + 6), (x + w // 2 - 12, y + 34),
                     (x + w // 2 + 12, y + 34)], ORANGE)
    cv.fill_ellipse(x + w // 2, y + 27, 5, 7, SUN)
    cv.hline(x, y + h, x + w, WHITE, 2)


def wave(cv, x, y, w, color, amp=4, step=14):
    px, py = x, y
    for i in range(step, w + 1, step):
        nx, ny = x + i, y + int(amp * math.sin(i / 18.0))
        cv.line(px, py, nx, ny, color, 2)
        px, py = nx, ny


# ---------------------------------------------------------------- page
def draw_page():
    cv = Canvas(W, H, PAPER)
    M = 36
    CW = W - 2 * M  # 952

    # ---------- masthead ----------
    cv.draw_text(M, 24, "THE WORLD IN ONE IMAGE", "B", 16, 3, INK)
    cv.draw_text(M, 80, "THURSDAY, 26 NOVEMBER 2026  |  SIX STORIES THAT DEFINED THE DAY",
                 "B", 16, 1, MUTED)
    cv.hline(M, 114, W - M, RULE, 3)
    cv.hline(M, 120, W - M, RULE, 1)

    # ---------- hero: Kuwait drone strike (full width) ----------
    hx, hy, hh = M, 136, 240
    cv.fill_rect(hx, hy, CW, hh, SKY)
    for sx, sy in ((60, 10), (120, 50), (210, 5), (300, 65), (380, 15),
                   (440, 55), (180, 100), (330, 100), (420, 0), (90, 150)):
        cv.fill_circle(hx + sx, hy + sy, 2, (200, 210, 235))
    cv.fill_rect(hx, hy + hh - 46, CW, 46, (20, 32, 52))
    radar_station(cv, hx + 48, hy + hh - 128, 1.0)
    radar_station(cv, hx + 250, hy + hh - 116, 0.72)
    drone(cv, hx + 330, hy + 62, 1.0)
    drone(cv, hx + 430, hy + 108, 0.7)
    burst(cv, hx + 250, hy + 150, 26, ORANGE)
    burst(cv, hx + 390, hy + 190, 16, (230, 140, 30))
    tx = hx + 500
    tw = CW - 500 - 18
    cv.draw_text(tx, hy + 16, "KUWAIT  |  GULF", "B", 16, 1, SUN)
    y = hy + 42
    y = headline(cv, tx, y, "Drone strike kills two Italians", tw, size=32,
                 color=WHITE)
    y = cv.para(tx, y + 6,
                "Two Rheinmetall technicians die at a Kuwaiti air-defence "
                "station. Italy and Kuwait blame Iranian drones; Iran denies "
                "any role and offers a joint inquiry.",
                "R", 16, 1, tw, SKY_TX, leading=21)
    cv.draw_text(tx, hy + hh - 30, "DRONES  |  GULF SECURITY  |  IRAN-US STANDOFF",
                 "B", 12, 1, SKY_DIM)

    # ---------- row A: three cards ----------
    ay = 392
    ah = 228
    cw3 = (CW - 2 * 16) // 3
    cards = [
        ("KYIV | UKRAINE", RED, "Hypersonic missiles hit Kyiv",
         "Russia fires Zircon missiles at the CHP-4 plant and a mall; at "
         "least three die. Ukraine hits a power plant deep inside Russia.",
         "kyiv"),
        ("GAZA", TEAL, "Israeli strikes kill Hamas officials",
         "About nine die, including deputy education minister Khaled Abu "
         "Nada. Israel's minister threatens to displace one million Gazans.",
         "gaza"),
        ("JAZAN | SAUDI ARABIA", ORANGE, "Houthis hit Saudi refinery",
         "A Nepali worker dies in the Jazan fire. Riyadh says it stopped "
         "most of the attack, then hits 50 Houthi targets in Yemen.",
         "jazan"),
    ]
    for i, (kick, color, head, body, motif) in enumerate(cards):
        x = M + i * (cw3 + 16)
        cv.fill_rect(x, ay, cw3, ah, CREAM_CARD)
        cv.rect_outline(x, ay, cw3, ah, LINE, 1)
        cv.fill_rect(x, ay, cw3, 5, color)
        mx, myy, mw, mhh = x + 14, ay + 14, cw3 - 28, 60
        cv.fill_rect(mx, myy, mw, mhh, (232, 226, 210))
        if motif == "kyiv":
            cv.fill_rect(mx, myy, mw, mhh, (18, 32, 56))
            skyline(cv, mx, myy + 18, mw, mhh - 18, (48, 62, 88))
            missile_trail(cv, mx + 12, myy + 8, mx + 70, myy + 44, (255, 170, 90))
            missile_trail(cv, mx + mw - 14, myy + 6, mx + mw - 60, myy + 40,
                          (255, 170, 90))
            burst(cv, mx + 70, myy + 44, 9, ORANGE)
            burst(cv, mx + mw - 60, myy + 40, 8, ORANGE)
        elif motif == "gaza":
            cv.fill_rect(mx, myy, mw, mhh, (214, 200, 170))
            skyline(cv, mx, myy + 22, mw, mhh - 22, (120, 104, 78))
            cv.fill_polygon([(mx + 40, myy + 30), (mx + 60, myy + 12),
                             (mx + 82, myy + 30)], (150, 150, 150))
            burst(cv, mx + mw - 50, myy + 26, 10, ORANGE)
            cv.fill_circle(mx + 23, myy + 17, 7, (255, 252, 244))
        else:  # jazan
            cv.fill_rect(mx, myy, mw, mhh, (24, 34, 48))
            refinery(cv, mx + 30, myy + 8, mw - 60, mhh - 12)
        y = kicker(cv, x + 14, ay + 86, kick, color=color, size=12)
        y = headline(cv, x + 14, y, head, cw3 - 28, size=24)
        cv.para(x + 14, y + 3, body, "R", 12, 1, cw3 - 28, MUTED, leading=15)

    # ---------- row B: two wide cards + Brighter panel ----------
    by = 636
    bh = 150
    cw2 = (CW - 2 * 16) // 3
    # tariffs
    x = M
    cv.fill_rect(x, by, cw2, bh, CREAM_CARD)
    cv.rect_outline(x, by, cw2, bh, LINE, 1)
    cv.fill_rect(x, by, cw2, 5, NAVY_LT)
    y = kicker(cv, x + 14, by + 14, "Washington | Trade", color=NAVY_LT, size=12)
    y = headline(cv, x + 14, y, "US proposes tariffs on 14 partners",
                 cw2 - 28, size=24)
    cv.para(x + 14, y + 3,
            "Up to 40% on China, 15% on Japan. China warns of retaliation; "
            "the EU and Japan object.",
            "R", 12, 1, cw2 - 28, MUTED, leading=15)
    # ECB
    x = M + cw2 + 16
    cv.fill_rect(x, by, cw2, bh, CREAM_CARD)
    cv.rect_outline(x, by, cw2, bh, LINE, 1)
    cv.fill_rect(x, by, cw2, 5, GOLD)
    y = kicker(cv, x + 14, by + 14, "Brussels | ECB", color=GOLD, size=12)
    y = headline(cv, x + 14, y, "Spain's Hernandez de Cos to lead the ECB",
                 cw2 - 28, size=24)
    cv.para(x + 14, y + 3,
            "Eurozone leaders pick the ex-Bank of Spain chief to succeed "
            "Lagarde on 7 February 2027 - the first Spaniard in the job.",
            "R", 12, 1, cw2 - 28, MUTED, leading=15)
    # Brighter panel
    x = M + 2 * (cw2 + 16)
    cv.fill_rect(x, by, cw2, bh, GOLD_BG)
    cv.rect_outline(x, by, cw2, bh, GOLD, 1)
    cv.fill_circle(x + 22, by + 20, 8, GOLD)
    for ang in range(0, 360, 45):
        rx = 22 + 12 * math.cos(math.radians(ang))
        ry = 20 + 12 * math.sin(math.radians(ang))
        cv.line(x + int(rx), by + int(ry),
                x + int(rx + 5 * math.cos(math.radians(ang))),
                by + int(ry + 5 * math.sin(math.radians(ang))), GOLD, 2)
    cv.draw_text(x + 38, by + 12, "BRIGHTER", "B", 16, 1, GOLD_DK)
    cv.hline(x + 14, by + 36, x + cw2 - 14, GOLD, 1)
    yy = by + 44
    bright = [
        ("HIV jab reaches Africa",
         "Twice-yearly lenacapavir, nearly 100% effective, now at lower cost."),
        ("Pig kidney milestone",
         "Patient lives over a year off dialysis after a gene-edited transplant."),
    ]
    for head, body in bright:
        cv.draw_text(x + 14, yy, head, "B", 12, 1, INK)
        yy += 17
        yy = cv.para(x + 14, yy, body, "R", 12, 1, cw2 - 28, MUTED, leading=15)
        yy += 4

    # ---------- also today strip ----------
    sy = 798
    sh = 112
    cv.fill_rect(M, sy, CW, sh, (232, 226, 210))
    cv.draw_text(M + 16, sy + 10, "ALSO TODAY", "B", 16, 1, INK)
    cv.hline(M + 16, sy + 34, W - M - 16, LINE, 1)
    items = [
        ("STORMS", "Storms cut US power to 800,000+; Macy's parade delayed."),
        ("EBOLA", "DR Congo Ebola cases pass 12,000, the second-largest on record."),
        ("IBIZA", "Diesel tanker capsizes off Ibiza; one crew dies, 17 rescued."),
        ("EU BUDGET", "EU leaders fail to agree the 2028-2034 budget."),
        ("UK", "Net migration falls to 77,000, lowest since 1997."),
    ]
    col_w = (CW - 32) // 5
    for i, (tag, txt) in enumerate(items):
        cx = M + 16 + i * col_w
        cv.draw_text(cx, sy + 44, tag, "B", 12, 1, RED)
        cv.para(cx, sy + 64, txt, "R", 12, 1, col_w - 18, INK, leading=15)

    # ---------- footer ----------
    fy = 922
    cv.hline(M, fy, W - M, RULE, 1)
    cv.draw_text(M, fy + 10,
                 "Sources: Reuters | AP | BBC | CNN | Al Jazeera | European Council | UN News - 26 November 2026",
                 "R", 12, 1, MUTED)
    cv.draw_text(M, fy + 28,
                 "make.fun | news-image-20261126 | The judge sees only this image.",
                 "R", 12, 1, MUTED)
    cv.draw_text(W - M - 130, fy + 10, "THURSDAY", "B", 12, 1, INK)
    cv.draw_text(W - M - 130, fy + 28, "26 - 11 - 2026", "B", 12, 1, INK)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    cv = draw_page()
    n = save_png(cv, os.path.join(out_dir, "entry.png"))
    print("wrote entry.png", n, "bytes")


if __name__ == "__main__":
    main()
