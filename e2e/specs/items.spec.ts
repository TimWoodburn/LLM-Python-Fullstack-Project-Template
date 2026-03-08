import { test, expect } from '@playwright/test';

test.describe('Item CRUD', () => {
    test('should create and delete an item', async ({ page }) => {
        await page.goto('http://nginx/', { waitUntil: 'networkidle' });

        // Verify we are loading correctly
        const banner = page.locator('#status-banner');
        await expect(banner).toBeVisible({ timeout: 30000 });

        // Wait for it to turn OK (polling should handle this)
        await expect(banner).toContainText('OK', { timeout: 30000 });

        // Create an item
        const itemName = `TestItem-${Date.now()}`;
        const itemDesc = 'Test Description';

        await page.getByLabel('Name:').fill(itemName);
        await page.getByLabel('Description:').fill(itemDesc);
        await page.getByRole('button', { name: /Submit/i }).click();

        // Verify it appears in the list
        await expect(page.locator(`text=${itemName}`)).toBeVisible();
        await expect(page.locator(`text=${itemDesc}`)).toBeVisible();

        // Delete the item
        const itemRow = page.getByRole('row', { name: itemName });
        await itemRow.getByRole('button', { name: /Delete/i }).click();

        // Verify it's gone
        await expect(page.locator(`text=${itemName}`)).not.toBeVisible();
    });
});
