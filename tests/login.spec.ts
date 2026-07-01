import { test, expect } from '@playwright/test';

test('has title', async ({ page }) => {
  await page.goto('https://petstore.octoperf.com/actions/Account.action?signonForm=');

  // Expect a title "to contain" a substring.
  //await page.pause();
  await expect.soft(page).toHaveTitle(/Demo/);
  
  
  //await page.locator('input[name="username"]').fill('one');
  // 1. 如果知道它是用來輸入帳號的，可以直接透過 name 屬性精準定位
  await page.getByRole('textbox', { name: 'username' });
  await page.locator('input[name="password"]').fill('one');
  await page.getByRole('button', { name: 'Login' }).click();


});


