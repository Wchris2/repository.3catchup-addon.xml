# -*- coding: utf-8 -*-

import sys
import xbmcgui
import xbmcplugin
import xbmc

HANDLE = int(sys.argv[1])

BASE_URL = "https://play.virginmediatelevision.ie/"


def add_item(name, url):
    item = xbmcgui.ListItem(label=name)
    item.setProperty("IsPlayable", "false")

    xbmcplugin.addDirectoryItem(
        handle=HANDLE,
        url=url,
        listitem=item,
        isFolder=False
    )


def main_menu():

    add_item(
        "Virgin Media Player",
        BASE_URL
    )

    add_item(
        "Live TV",
        BASE_URL + "live"
    )

    add_item(
        "Catch-up",
        BASE_URL + "catch-up"
    )

    add_item(
        "Shows",
        BASE_URL + "shows"
    )

    xbmcplugin.endOfDirectory(HANDLE)


if __name__ == "__main__":
    main_menu()
