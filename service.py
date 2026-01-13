from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_cache(
    db: Session, resources: ResourceManager, raw_data: schemas.PostCache
):
    cache1: str = raw_data.cache1
    cache2: str = raw_data.cache2

    # Cache Set Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_69cd2c3c9d8e446ba54c0713ec43753e"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            url = f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{cache1}"
            print(f"Sending request to: {url}")
            set_response = await client.post(
                url,
                headers=await resources.get_platform_auth_headers(),
                json={"value": cache2, "metadata": {}},
            )
            print(f"Response: {set_response.status_code} - {set_response.text}")

        if set_response.status_code in [200, 201]:
            response_data = set_response.json()
            test1 = {
                "success": True,
                "key": cache1,
                "value": cache2,
                "ttl": response_data.get("ttl"),
                "size": response_data.get("size", len(str(cache2).encode("utf-8"))),
                "metadata": response_data.get("metadata", {}),
            }
        else:
            test1 = {
                "success": False,
                "error": f"HTTP {set_response.status_code}: {set_response.text}",
                "key": cache1,
            }
    except Exception as e:
        test1 = {"success": False, "error": str(e), "key": cache1}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"test1": test1},
    }
    return res
