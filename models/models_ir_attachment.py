# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

import base64
import contextlib
import hashlib
import io
import itertools
import logging
import mimetypes
import os
import re
import uuid

from collections import defaultdict
from PIL import Image

from odoo import api, fields, models, SUPERUSER_ID, tools, _
from odoo.exceptions import AccessError, ValidationError, UserError
from odoo.tools import config, human_size, str2bool, consteq
from odoo.tools.mimetypes import guess_mimetype

_logger = logging.getLogger(__name__)

class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    # Odoo 20: ir.attachment.check() quedó obsoleto (el acceso se evalúa con
    # ir.access). El permiso amplio del grupo jobcostphasecat.group_attachment_user
    # ahora es la regla access_ir_attachment_group_attachment_user de
    # security/ir.access.csv.
