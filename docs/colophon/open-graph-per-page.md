---
title: Open graph per page
type: note
tags:
    - colophon
    - open-graph
    - pkm
---

!!! info "Current status"

    Working.


## Status and operation

All work is done via `mkdocs` templates (see `overrides/main.html`) and configuration. By default all pages will use `mkdocs.yml` configuration for 

- `title`
- `description`
- image URL, type, width/height (`extras::open_graph`)

But can be overridden on a page specific level by frontmatter

- `title` - textual title
- `description` - textual description
- `image` - URL for image
- `image_type` - mime type for image
- `image_width` and `image_height` - image dimensions


## Background

[Open Graph](https://ogp.me) is a protocol that enables any web page to become a rich object in a social graph. Implement method to create a 

- [x] default open graph set up for the site
- [x] allow page specific open graph metadata to be added
- [ ] auto-generate custom images (e.g. [dev.to example](https://dev.to/francozanardi/fast-declarative-open-graph-image-generation-in-python-4nd3)) __unlikely__


## Open Graph basics

Open graph tags are added to the `<head>` section of a webpage's HTML. 

Open graph tags

- `og:title` - object title.
- 'og:image' - image URL that represents the object.
- `og:description` - a brief description of the object.
- `og:url` - canonical URL of the object.

e.g. 

```html
<meta property="og:title" content="Example Title" />
<meta property="og:description" content="This is an example description." />
<meta property="og:image" content="https://example.com/image.jpg" />
<meta property="og:url" content="https://example.com/page.html" />
```

## Design

### Default configuration

- Define default site open graph metadata in the `mkdocs.yml` configuration file.
- Modify each template to use the default open graph metadata.

    - URL should be dynamically set to the current page URL.

### Page specific configuration

- Specify page specific open graph metadata in the page's front matter.

    - Figure out which metadata files to support

        - `og-title` from existing page title
        - `og-description` - new metadata field
        - `og-image` - new metadata field

- Modify the template to handle the page specific


## Implementation

### Changes

- `mkdocs.yml`
    - MkDocs configuration file
    - add site specific open graph values to the `extras:` section
- `base.html` 
  - the template containing the `<head>` section
  - added macros to add default open graph metadata, or page specific metadata if provided

### Usage - page

Can add the following to the page meta data

- `image: <image-url>` - URL of the image to use for the page
- `description: <description-text>` - description text for the page

These may eventually be used to display the page.

### Images

[One recommendation](https://doinwp.com/og-image-size-and-requirements/) 

- provide both 1200x630 (rectangular) and 1200x1200 (square) images
- less than 300Kb
- use JPG or PNG format

Use `assets/memex-ficus-small.jpeg` as the default image.

!!! note "File size and dimensions issue with images"

    All current images in memex are designed for display not for open graph use. Especially the page specific images added by author.






