{{- $slug := replaceRE `^\d{4}-\d{2}-\d{2}-` "" .File.ContentBaseName -}}
---
title: {{ replace $slug "-" " " | title | jsonify }}
date: {{ .Date }}
author: Tyler Miller
draft: true
slug: {{ $slug | urlize | jsonify }}
description: ""
tags: []
---
