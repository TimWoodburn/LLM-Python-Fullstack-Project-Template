[LLM-Python-Fullstack-Project-Template](../../README.md) > [Development](README.md) > API Reference
> *Version: 1.6.0 | Last Updated: 2026-03-10*

# API Reference

This document provides the technical specification for the core API endpoints of the template.

## 1. Health & Infrastructure

### `GET /health`
Returns the status of the API and its primary dependencies.

**Response (200 OK)**
```json
{
  "status": "ok",
  "storage": "ok"
}
```
*Possible `storage` values: `ok`, `error`*

---

## 2. Items Resource

### `GET /api/v1/items`
Retrieves a list of all items currently stored in the system.

**Response (200 OK)**
```json
{
  "items": [
    {
      "id": "item-uuid",
      "name": "Example Item",
      "description": "Standard boilerplate description."
    }
  ]
}
```

### `POST /api/v1/items`
Creates a new item and persists it to the storage backend.

**Request Body**
```json
{
  "name": "New Item",
  "description": "A description of the new item."
}
```

**Response (200 OK)**
```json
{
  "id": "newly-created-uuid",
  "name": "New Item",
  "description": "A description of the new item."
}
```

### `DELETE /api/v1/items/{id}`
Deletes an item by its unique identifier.

**Response (200 OK)**
*Empty body or success confirmation.*

---

## 3. Architecture Context

The API follows a 5-tier hierarchy:
1. **Enterprise**: Branding and global policies.
2. **System**: The overall Docker Compose orchestration.
3. **Subsystem**: Independent services (Backend, Frontend, Nginx).
4. **Component**: Major service modules (e.g., `item_service`).
5. **Module**: Individual file-level logic.

[Back to Development](README.md) | [Back to Documentation Index](../../README.md)
