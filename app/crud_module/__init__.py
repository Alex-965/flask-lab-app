from flask import Blueprint

crud_bp = Blueprint('crud', __name__, url_prefix='/hotel')

from . import models
from . import routes
from . import forms