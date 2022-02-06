# Patchwork - automated patch tracking system
# Copyright (C) 2021 Andriy Gelman <andriy.gelman@gmail.com>
#
# SPDX-License-Identifier: GPL-2.0-or-later

from django.shortcuts import get_object_or_404
from django.shortcuts import render

from patchwork.models import Check

def build_detail(request, check_id):
    check = get_object_or_404(Check, id=check_id)

    context = {}
    context['description_long'] = check.description_long
    return render(request, 'patchwork/build.html', context)
