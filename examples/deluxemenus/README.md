# DeluxeMenus pages

DeluxeMenus loads only the menus listed under `gui_menus` in its `config.yml`. Add each page there, then put its YAML file in `plugins/DeluxeMenus/gui_menus/`.

This example opens a shop with `/shop` and links it to a second page:

```yaml
gui_menus:
  shop:
    file: shop.yml
  shop_projectiles:
    file: shop_projectiles.yml
```

The `shop.yml` page needs an `open_command` and a button that uses `[openguimenu] shop_projectiles`. The second page can return with `[openguimenu] shop`. Both files are in this directory.

Merge the `gui_menus` entries into the existing config. After editing, run `/dm reload` from the server console and check the log for the number of loaded menus. The example has no purchase commands; add prices and transaction commands for your own economy, then test them on a non-production server.
